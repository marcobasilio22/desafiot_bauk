from sqlalchemy import Column, Integer, Numeric
from sqlalchemy.orm import relationship
from core.connection import Base
from models.transactions_entity import TransactionsEntity

class AccountsEntity(Base):
    __tablename__ = 'accounts'

    id = Column(Integer, primary_key=True, autoincrement=True)
    balance = Column(Numeric(10, 2), nullable=False)

    users = relationship('UsersEntity', back_populates='account')
    debited_transactions = relationship(
        'TransactionsEntity',
        foreign_keys=[TransactionsEntity.debitedAccountId],
        back_populates='debited_account'
    )

    credited_transactions = relationship(
        'TransactionsEntity',
        foreign_keys=[TransactionsEntity.creditedAccountId],
        back_populates='credited_account'
    )
