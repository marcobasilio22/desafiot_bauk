from sqlalchemy.orm import Session
from sqlalchemy import select

class EnumeratorsTools:
    @staticmethod
    def get_enumerator_id(session: Session, model, value):
        column_attr = getattr(model, "enumerator", None)
        if column_attr is None:
            raise ValueError(f"The column 'enumerator' does not exist in {model.__name__}.")

        query = select(model.id).where(column_attr == value)
        result = session.execute(query).scalar_one_or_none()
        return result

    @staticmethod
    def get_enumerator_obj(session: Session, model, value):
        column_attr = getattr(model, "enumerator", None)
        if column_attr is None:
            raise ValueError(f"The column 'enumerator' does not exist in {model.__name__}.")

        query = select(model).where(column_attr == value)
        result = session.execute(query).scalar_one_or_none()
        return result
