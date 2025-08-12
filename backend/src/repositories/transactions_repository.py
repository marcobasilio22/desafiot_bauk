from decimal import Decimal
from sqlalchemy import func
from repositories import EnumeratorsTools, UsersRepository
from models import (
    TransactionsEntity,
    UsersEntity,
)

class TransactionsRepository:
    def __init__(self, session):
        self.session = session
        self.get_enumerator = EnumeratorsTools()
        self.user_repository = UsersRepository(self.session)

    def create(self, 
        debited_account: object, 
        credited_account: object,
        value: Decimal
    ):
        transaction = TransactionsEntity()
        transaction.debited_account = debited_account
        transaction.credited_account = credited_account
        transaction.value = value

        try:
            self.session.add(transaction)
            self.session.commit()
        except Exception as e:
            self.session.rollback()
            raise e

        return transaction
    
    def transfer_value(self,
        debited_user: object,
        credited_user: object,
        value: Decimal,
    ):
        value = Decimal(str(value))  
        debited_user.account.balance -= value
        credited_user.account.balance += value
        
        self.session.commit()

        return debited_user.account.balance
    
    def get_transactions_history(self, user_id: int, start_date=None, end_date=None, transaction_type=None):
        user = self.session.query(UsersEntity).filter(UsersEntity.id == user_id).one_or_none()
        if not user:
            return []

        account_id = user.account_id

        query_debited = (
            self.session.query(TransactionsEntity)
            .filter(TransactionsEntity.debitedAccountId == account_id)
        )
        query_credited = (
            self.session.query(TransactionsEntity)
            .filter(TransactionsEntity.creditedAccountId == account_id)
        )

        if start_date:
            query_debited = query_debited.filter(func.date(TransactionsEntity.created_at) >= start_date)
            query_credited = query_credited.filter(func.date(TransactionsEntity.created_at) >= start_date)

        if end_date:
            query_debited = query_debited.filter(func.date(TransactionsEntity.created_at) <= end_date)
            query_credited = query_credited.filter(func.date(TransactionsEntity.created_at) <= end_date)

        if transaction_type == "cash-in":
            final_query = query_credited
        elif transaction_type == "cash-out":
            final_query = query_debited
        else:
            final_query = query_debited.union_all(query_credited)

        return final_query.all()
