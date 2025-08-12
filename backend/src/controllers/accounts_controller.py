from repositories import (
    UsersRepository,
    AccountsRepository
    )
from utils.context import Context
from utils import logger_config
from errors.custom_errors import GenericNotFound
from controllers import BaseController
import logging

logger_config()

class AccountsController(BaseController):
    def __init__(self, context: Context) -> None:
        super().__init__(context, __name__)
        self.user_repository = UsersRepository(self.session)
        self.account_repository = AccountsRepository(self.session)
        self.log = logging.getLogger(__name__)

    def get_balance(self, user_id: int):
        user = self.user_repository.get_user_by_id(user_id=user_id)
        
        self.log.info("Accounts Get Balance: Started.")

        if not user:
            raise GenericNotFound("User", user_id)
        
        balance = self.account_repository.get_balance(user=user)

        if not balance:
            raise GenericNotFound("Account", user_id)
        
        self.log.info("Accounts Get Balance: Finished.")

        return balance