from repositories import EnumeratorsTools
from models import AccountsEntity, UsersEntity
from decimal import Decimal

class AccountsRepository:
    def __init__(self, session):
        self.session = session
        self.get_enumerator = EnumeratorsTools()

    def create_partial(self, balance: Decimal):
        account = AccountsEntity()
        account.balance = balance
        self.session.add(account)
        self.session.flush()
        return account
    
    def get_balance(self, user: object):
        result = (
            self.session.query(UsersEntity, AccountsEntity)
            .outerjoin(AccountsEntity, UsersEntity.account_id == AccountsEntity.id)
            .filter(UsersEntity.account == user) 
            .first()
        )

        if result:
            user, account = result
        return account