"""
Seed script for LeafLedger database.
Run: python seed_data.py

Seeds all tables with mock data. Uses the app's own hash_password
function so passwords are always generated correctly.
"""

from sqlmodel import Session

from core.security import hash_password
from database import create_db_and_tables, engine
from models.nursery import Nursery
from models.plant import Plant, Category
from models.user import User
from enums.role import Role
from enums.plant import DifficultyLevel

DEFAULT_PASSWORD = "Password@123"


def seed():
    create_db_and_tables()

    with Session(engine) as session:
        # ── Nurseries ──────────────────────────────────
        nurseries = [
            Nursery(name="Green Valley Nursery", email="contact@greenvalley.com"),
            Nursery(name="Bloom Garden Center", email="info@bloomgarden.com"),
            Nursery(name="Tropical Paradise Plants", email="hello@tropicalparadise.com"),
            Nursery(name="Urban Jungle Co.", email="support@urbanjungle.co"),
            Nursery(name="Sunshine Succulents", email="orders@sunshinesucculents.com"),
        ]
        for n in nurseries:
            session.add(n)
        session.commit()
        for n in nurseries:
            session.refresh(n)

        # ── Users ──────────────────────────────────
        hashed_pw = hash_password(DEFAULT_PASSWORD)
        users = [
            User(name="Admin User", email="admin@leafledger.com", hashed_password=hashed_pw, role=Role.ADMIN, nursery_id=nurseries[0].id),
            User(name="Jane Smith", email="jane@greenvalley.com", hashed_password=hashed_pw, role=Role.USER, nursery_id=nurseries[0].id),
            User(name="Bob Wilson", email="bob@bloomgarden.com", hashed_password=hashed_pw, role=Role.USER, nursery_id=nurseries[1].id),
            User(name="Alice Green", email="alice@tropicalparadise.com", hashed_password=hashed_pw, role=Role.ADMIN, nursery_id=nurseries[2].id),
            User(name="Charlie Brown", email="charlie@urbanjungle.co", hashed_password=hashed_pw, role=Role.USER, nursery_id=nurseries[3].id),
        ]
        for u in users:
            session.add(u)
        session.commit()

        # ── Categories ──────────────────────────────────
        categories = [
            Category(name="Succulents", description="Low-maintenance drought-resistant plants"),
            Category(name="Tropical", description="Lush tropical plants for warm environments"),
            Category(name="Flowering", description="Plants known for their beautiful blooms"),
            Category(name="Herbs", description="Edible herbs for cooking and wellness"),
            Category(name="Ferns", description="Shade-loving leafy green plants"),
            Category(name="Cacti", description="Desert plants with spines and unique shapes"),
        ]
        for c in categories:
            session.add(c)
        session.commit()
        for c in categories:
            session.refresh(c)

        # ── Plants ──────────────────────────────────
        plants = [
            Plant(name="Aloe Vera", description="A versatile succulent known for its healing gel", scientific_name="Aloe barbadensis", category_id=categories[0].id, price=12.99, stock_quantity=50, difficulty_level=DifficultyLevel.EASY, is_indoor=True),
            Plant(name="Snake Plant", description="Hardy indoor plant that purifies air", scientific_name="Sansevieria trifasciata", category_id=categories[0].id, price=18.50, stock_quantity=35, difficulty_level=DifficultyLevel.EASY, is_indoor=True),
            Plant(name="Monstera Deliciosa", description="Iconic tropical plant with split leaves", scientific_name="Monstera deliciosa", category_id=categories[1].id, price=45.00, stock_quantity=15, low_stock_threshold=3, difficulty_level=DifficultyLevel.MEDIUM, is_indoor=True),
            Plant(name="Bird of Paradise", description="Stunning tropical plant with orange blooms", scientific_name="Strelitzia reginae", category_id=categories[1].id, price=65.00, stock_quantity=8, low_stock_threshold=3, difficulty_level=DifficultyLevel.HARD, is_indoor=False),
            Plant(name="Peace Lily", description="Elegant white flowering indoor plant", scientific_name="Spathiphyllum wallisii", category_id=categories[2].id, price=22.00, stock_quantity=40, difficulty_level=DifficultyLevel.EASY, is_indoor=True),
            Plant(name="Orchid Phalaenopsis", description="Popular flowering orchid in various colors", scientific_name="Phalaenopsis spp.", category_id=categories[2].id, price=35.00, stock_quantity=20, difficulty_level=DifficultyLevel.MEDIUM, is_indoor=True),
            Plant(name="Basil", description="Aromatic herb essential for Italian cooking", scientific_name="Ocimum basilicum", category_id=categories[3].id, price=5.99, stock_quantity=100, low_stock_threshold=10, difficulty_level=DifficultyLevel.EASY, is_indoor=False),
            Plant(name="Rosemary", description="Fragrant evergreen herb for cooking", scientific_name="Salvia rosmarinus", category_id=categories[3].id, price=7.50, stock_quantity=80, low_stock_threshold=10, difficulty_level=DifficultyLevel.EASY, is_indoor=False),
            Plant(name="Boston Fern", description="Classic hanging fern with arching fronds", scientific_name="Nephrolepis exaltata", category_id=categories[4].id, price=19.99, stock_quantity=25, difficulty_level=DifficultyLevel.MEDIUM, is_indoor=True),
            Plant(name="Maidenhair Fern", description="Delicate fern with tiny fan-shaped leaves", scientific_name="Adiantum raddianum", category_id=categories[4].id, price=16.00, stock_quantity=12, low_stock_threshold=3, difficulty_level=DifficultyLevel.HARD, is_indoor=True),
            Plant(name="Golden Barrel Cactus", description="Round cactus with golden spines", scientific_name="Echinocactus grusonii", category_id=categories[5].id, price=28.00, stock_quantity=18, difficulty_level=DifficultyLevel.EASY, is_indoor=False),
            Plant(name="Prickly Pear", description="Flat-padded cactus with edible fruit", scientific_name="Opuntia ficus-indica", category_id=categories[5].id, price=22.50, stock_quantity=10, low_stock_threshold=3, difficulty_level=DifficultyLevel.EASY, is_indoor=False),
            Plant(name="Fiddle Leaf Fig", description="Trendy indoor tree with large violin-shaped leaves", scientific_name="Ficus lyrata", category_id=categories[1].id, price=55.00, stock_quantity=0, low_stock_threshold=3, difficulty_level=DifficultyLevel.HARD, is_indoor=True, is_available=False),
            Plant(name="Lavender", description="Fragrant purple flowering herb", scientific_name="Lavandula angustifolia", category_id=categories[2].id, price=9.99, stock_quantity=60, low_stock_threshold=10, difficulty_level=DifficultyLevel.EASY, is_indoor=False),
            Plant(name="Pothos", description="Easy trailing vine perfect for beginners", scientific_name="Epipremnum aureum", category_id=categories[1].id, price=14.00, stock_quantity=45, difficulty_level=DifficultyLevel.EASY, is_indoor=True),
        ]
        for p in plants:
            session.add(p)
        session.commit()

        print(f"Seeded: {len(nurseries)} nurseries, {len(users)} users, {len(categories)} categories, {len(plants)} plants")
        print(f"All users have password: {DEFAULT_PASSWORD}")


if __name__ == "__main__":
    seed()
