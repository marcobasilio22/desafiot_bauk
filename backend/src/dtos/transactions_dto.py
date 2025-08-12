from models import TransactionsEntity
from typing import List

class TransactionsDTO:
    @staticmethod
    def to_create_dto(transaction: TransactionsEntity) -> dict:
        return {
            "transaction_id": transaction.id,
            "value": float(transaction.value),
            "date": transaction.created_at.strftime("%Y-%m-%d %H:%M:%S") if transaction.created_at else None,
            "debited_account_id": transaction.debitedAccountId,
            "credited_account_id": transaction.creditedAccountId,
        }
    
    def to_detail_dto(transaction: TransactionsEntity, current_user_id: int) -> dict:
        debited_account_user_id = None
        if transaction.debited_account and transaction.debited_account.users:
            debited_account_user_id = transaction.debited_account.users[0].id

        credited_account_user_id = None
        if transaction.credited_account and transaction.credited_account.users:
            credited_account_user_id = transaction.credited_account.users[0].id
            
        if credited_account_user_id == current_user_id:
            transaction_type = "cash-in"
        elif debited_account_user_id == current_user_id:
            transaction_type = "cash-out"
        else:
            transaction_type = "unknown"

        return {
            "transaction_id": transaction.id,
            "debited_account_id": transaction.debitedAccountId,
            "credited_account_id": transaction.creditedAccountId,
            "value": float(transaction.value),
            "created_at": transaction.created_at.isoformat(),
            "debited_account_user_id": debited_account_user_id,
            "credited_account_user_id": credited_account_user_id,
            "transaction_type": transaction_type
        }
    
    @staticmethod
    def get_list_dto(transactions: List[TransactionsEntity], current_user_id: int) -> List[dict]:
        return [TransactionsDTO.to_detail_dto(transaction, current_user_id)for transaction in transactions]
