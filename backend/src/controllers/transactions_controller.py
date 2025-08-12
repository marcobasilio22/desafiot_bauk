from errors.custom_errors import (
    TransferToSameAccount,
    InsufficientBalance,
    TransactionError,
    TransactionHistoryError,
    GenericNotFound,
    GenericCreationError,
    NotFoundCashIn,
    NotFoundCashOut
    )
from utils.context import Context
from utils import (
    logger_config
    )
from repositories import (
    UsersRepository,
    AccountsRepository,
    TransactionsRepository
    )
from controllers import BaseController
import logging

logger_config()

class TransactionsController(BaseController):
    def __init__(self, context: Context) -> None:
        super().__init__(context, __name__)
        self.user_repository = UsersRepository(self.session)
        self.account_repository = AccountsRepository(self.session)
        self.transactions_repository = TransactionsRepository(self.session)
        self.log = logging.getLogger(__name__)

    def transaction(self, user_id: int, schema: dict):
        destination_username = schema["destination_username"]
        value = schema["value"]

        self.log.info("Transaction: Started.")

        origin_user = self.user_repository.get_user_by_id(user_id=user_id)
        if not origin_user:
            raise GenericNotFound("User", user_id)

        target_user = self.user_repository.get_user(username=destination_username)        
        if not target_user:
            raise GenericNotFound("User", destination_username)
            
        if origin_user.account.balance <= value:
            raise InsufficientBalance(origin_user.account.balance, value)

        if origin_user.id == target_user.id:
            raise TransferToSameAccount(origin_user.id, target_user.id)
        
        self.log.info("Transaction: All reviews completed.")

        transfer_value = self.transactions_repository.transfer_value(
            debited_user=origin_user,
            credited_user=target_user,
            value=value
        )

        self.log.info("Transaction: Amount transferred.")

        if not transfer_value:
            raise TransactionError(origin_user.id, target_user.id)
        
        register_transaction = self.transactions_repository.create(
            debited_account=origin_user.account,
            credited_account=target_user.account,
            value=value
        )

        self.log.info("Transaction: Register transaction in database.")

        if not register_transaction:
            raise GenericCreationError("Transaction")
        
        self.log.info("Transaction: Finished.")

        return register_transaction
    
    def get_transaction_history(self, user_id: int, start_date=None, end_date=None, transaction_type=None):
        user = self.user_repository.get_user_by_id(user_id=user_id)
        if not user:
            raise GenericNotFound("User", user_id)
        
        self.log.info("Transaction History: Started.")
        
        transaction_history = self.transactions_repository.get_transactions_history(
            user_id=user_id,
            start_date=start_date,
            end_date=end_date,
            transaction_type=transaction_type
        )

        if not transaction_history and transaction_type == "cash-in":
            raise NotFoundCashIn(user_id)
        
        if not transaction_history and transaction_type == "cash-out":
            raise NotFoundCashOut(user_id)
        
        if not transaction_history:
            raise TransactionHistoryError(user_id)
        
        self.log.info("Transaction History: Finished.")
        
        return transaction_history