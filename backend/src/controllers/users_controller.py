import bcrypt
from sqlalchemy.exc import SQLAlchemyError
from utils.context import Context
from utils import (
    logger_config,
    create_access_token
    )
from errors.custom_errors import (
    GenericNotFound,
    GenericCreationError,
    LoginError,
    UserAlreadyExists
    )
from repositories import (
    UsersRepository,
    AccountsRepository
    )
import logging
from controllers import BaseController
from constants import BASE_VALUE

logger_config()

class UsersController(BaseController):
    def __init__(self, context: Context) -> None:
        super().__init__(context, __name__)
        self.user_repository = UsersRepository(self.session)
        self.account_repository = AccountsRepository(self.session)
        self.log = logging.getLogger(__name__)

    def create_user(self, schema: dict):
        username = schema["username"]
        password = schema["password"]

        self.log.info("Create User: Started.")

        password_bytes = password.encode("utf-8")
        password_hash = bcrypt.hashpw(password_bytes, bcrypt.gensalt()).decode("utf-8")
        self.log.info("Create User: Encrypting Password.")

        get_user = self.user_repository.get_user(username=username)

        if get_user:
            raise UserAlreadyExists(get_user.username)

        try:
            account = self.account_repository.create_partial(balance=BASE_VALUE)

            user = self.user_repository.create_partial(
                username=username,
                password_hash=password_hash,
                account=account
            )

            self.session.commit()

            self.log.info("Create User: Finished.")
            return user

        except SQLAlchemyError as e:
            self.session.rollback()
            self.log.error(f"Create User: Error occurred. {str(e)}")
            raise GenericCreationError("User")

    def validate_login(self, schema:dict):
        username = schema["username"]
        password = schema["password"]

        self.log.info("Validate User: Started.")

        user = self.user_repository.validate_user(username=username)
        if not user:
            raise GenericNotFound("User", username)

        password_bytes = password.encode("utf-8")
        password_hash_from_db = user.password.encode("utf-8")

        if not bcrypt.checkpw(password_bytes, password_hash_from_db):
            raise LoginError(username, password)
        
        self.log.info("Validate User: password encrypted.")

        token_payload = {
            "user_id": user.id,
            "username": user.username,
        }

        token = create_access_token(token_payload)

        self.log.info("Validate User: Finished.")

        return user, token