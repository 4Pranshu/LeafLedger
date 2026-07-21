"""
RAG service for LeafLedger chatbot.
Uses sklearn TF-IDF vectorizer for local embeddings (no external API needed)
and pgvector for similarity search, with a LangGraph ReAct agent + Groq LLM.
"""

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage
from langchain_core.tools import tool
from langgraph.prebuilt import create_react_agent
from sqlmodel import Session, select, text

from config import settings
from models.plant import Plant
from models.plant_embedding import PlantEmbedding

# Initialize LLM
llm = ChatGroq(
    model=settings.GROQ_MODEL,
    api_key=settings.GROQ_API_KEY,
    temperature=0.3,
)

# TF-IDF Vectorizer (fitted during embedding)
_vectorizer: TfidfVectorizer | None = None

SYSTEM_PROMPT = """You are LeafLedger Assistant, a helpful chatbot for the LeafLedger plant nursery platform.
You answer user questions about available plants, their prices, stock, difficulty levels, and categories.

RULES:
- Only reference plants that appear in the retrieved context.
- If no relevant plants are found, say so honestly.
- Keep responses concise, friendly, and accurate.
- Always mention specific plant names, prices, and availability when relevant.
"""

EMBEDDING_DIM = 384  # Fixed dimension for TF-IDF vectors (padded/truncated)


def _build_plant_text(plant: Plant) -> str:
    """Build a text representation of a plant for embedding."""
    parts = [
        f"Name: {plant.name}",
        f"Description: {plant.description or 'N/A'}",
        f"Scientific Name: {plant.scientific_name or 'N/A'}",
        f"Price: ${plant.price:.2f}",
        f"Stock: {plant.stock_quantity} units",
        f"Difficulty: {plant.difficulty_level.value}",
        f"Indoor: {'Yes' if plant.is_indoor else 'No'}",
        f"Available: {'Yes' if plant.is_available else 'No'}",
    ]
    return " | ".join(parts)


def _normalize_vector(vec: np.ndarray, target_dim: int = EMBEDDING_DIM) -> list[float]:
    """Normalize a vector to a fixed dimension by padding or truncating."""
    if len(vec) >= target_dim:
        result = vec[:target_dim]
    else:
        result = np.pad(vec, (0, target_dim - len(vec)))
    # L2 normalize
    norm = np.linalg.norm(result)
    if norm > 0:
        result = result / norm
    return result.tolist()


def embed_all_plants(session: Session) -> int:
    """Embed all plants using TF-IDF and store in plant_embedding table."""
    global _vectorizer

    plants = session.exec(select(Plant)).all()
    if not plants:
        return 0

    # Build text corpus
    texts = [_build_plant_text(plant) for plant in plants]

    # Fit TF-IDF vectorizer
    _vectorizer = TfidfVectorizer(max_features=EMBEDDING_DIM)
    tfidf_matrix = _vectorizer.fit_transform(texts)

    count = 0
    for i, plant in enumerate(plants):
        content = texts[i]
        embedding = _normalize_vector(tfidf_matrix[i].toarray().flatten())

        # Upsert
        existing = session.exec(
            select(PlantEmbedding).where(PlantEmbedding.plant_id == plant.id)
        ).first()

        if existing:
            existing.content = content
            existing.embedding = embedding
        else:
            plant_emb = PlantEmbedding(
                plant_id=plant.id,
                content=content,
                embedding=embedding,
            )
            session.add(plant_emb)

        count += 1

    session.commit()
    return count


def _get_vectorizer(session: Session) -> TfidfVectorizer:
    """Get or rebuild the TF-IDF vectorizer from existing plant data."""
    global _vectorizer
    if _vectorizer is not None:
        return _vectorizer

    plants = session.exec(select(Plant)).all()
    texts = [_build_plant_text(plant) for plant in plants]

    _vectorizer = TfidfVectorizer(max_features=EMBEDDING_DIM)
    _vectorizer.fit(texts)
    return _vectorizer


def embed_text(text_content: str, session: Session) -> list[float]:
    """Generate embedding for a text string using TF-IDF."""
    vectorizer = _get_vectorizer(session)
    vec = vectorizer.transform([text_content]).toarray().flatten()
    return _normalize_vector(vec)


def search_similar_plants(query: str, session: Session, top_k: int = 5) -> list[dict]:
    """Search for plants similar to the query using pgvector cosine similarity."""
    query_embedding = embed_text(query, session)

    results = session.exec(
        text("""
            SELECT pe.plant_id, pe.content,
                   1 - (pe.embedding <=> :query_vec::vector) as similarity
            FROM plant_embedding pe
            JOIN plant p ON p.id = pe.plant_id
            WHERE p.is_available = true
            ORDER BY pe.embedding <=> :query_vec::vector
            LIMIT :top_k
        """),
        params={"query_vec": str(query_embedding), "top_k": top_k},
    ).all()

    return [
        {"plant_id": r[0], "content": r[1], "similarity": r[2]}
        for r in results
    ]


def chat(question: str, session: Session) -> dict:
    """Process a user question using RAG: retrieve relevant plants, then generate answer with LangGraph agent."""

    # Step 1: Retrieve relevant plants via vector search
    retrieved = search_similar_plants(question, session, top_k=5)

    if not retrieved:
        return {
            "answer": "I couldn't find any relevant plants in the inventory. Please try a different question.",
            "sources": [],
        }

    # Build context from retrieved plants
    context_parts = []
    source_names = []
    for item in retrieved:
        context_parts.append(item["content"])
        name = item["content"].split(" | ")[0].replace("Name: ", "")
        source_names.append(name)

    context = "\n\n".join(context_parts)

    # Step 2: Create a retrieval tool for the agent
    @tool
    def search_plants(query: str) -> str:
        """Search the plant inventory for plants matching the query."""
        results = search_similar_plants(query, session, top_k=5)
        if not results:
            return "No matching plants found."
        return "\n\n".join(r["content"] for r in results)

    # Step 3: Create ReAct agent with LangGraph
    agent = create_react_agent(
        model=llm,
        tools=[search_plants],
        prompt=SYSTEM_PROMPT,
    )

    # Step 4: Invoke agent with the context already retrieved
    messages = [
        SystemMessage(content=f"Retrieved plant data from inventory:\n\n{context}"),
        HumanMessage(content=question),
    ]

    response = agent.invoke({"messages": messages})

    # Extract final answer from agent response
    final_message = response["messages"][-1]
    answer = final_message.content

    return {
        "answer": answer,
        "sources": list(set(source_names)),
    }
