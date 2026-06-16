from sqlmodel import Session, select

from models.plant import Category


def chk_category_exist(category_id: int, session: Session) -> bool:
    exist = session.get(Category, category_id)
    if exist:
        return True
    else:
        return False
