from models import AccountsEntity

class AccountDTO:
    @staticmethod
    def to_details_dto(account: AccountsEntity) -> dict:
        account_dto = {
            "id": account.id,
            "balance": account.balance
        }
        return account_dto