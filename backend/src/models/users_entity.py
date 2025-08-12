from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from core.connection import Base

class UsersEntity(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(255), nullable=False, unique=True)
    password = Column(String(255), nullable=False)
    account_id = Column(Integer, ForeignKey('accounts.id'), nullable=False)

    account = relationship('AccountsEntity', back_populates='users')