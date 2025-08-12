from sqlalchemy import Column, Integer, Numeric, ForeignKey, DateTime, func
from sqlalchemy.orm import relationship
from core.connection import Base

class TransactionsEntity(Base):
    __tablename__ = 'transactions'

    id = Column(Integer, primary_key=True, autoincrement=True)
    debitedAccountId = Column('debitedaccountid', Integer, ForeignKey('accounts.id'), nullable=False)
    creditedAccountId = Column('creditedaccountid', Integer, ForeignKey('accounts.id'), nullable=False)
    value = Column(Numeric(10, 2), nullable=False)
    created_at = Column(DateTime, nullable=False, server_default=func.now())

    debited_account = relationship('AccountsEntity', foreign_keys=[debitedAccountId], back_populates='debited_transactions')
    credited_account = relationship('AccountsEntity', foreign_keys=[creditedAccountId], back_populates='credited_transactions')
