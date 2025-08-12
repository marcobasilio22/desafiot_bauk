from repositories import EnumeratorsTools
from models import UsersEntity

class UsersRepository:
    def __init__(self, session):
        self.session = session
        self.get_enumerator = EnumeratorsTools()

    def create_partial(self, username: str, password_hash: str, account: object):
        user = UsersEntity()
        user.username = username
        user.password = password_hash
        user.account = account
        self.session.add(user)
        self.session.flush()
        return user
    
    def get_user(self, username:str):
        user = self.session.query(UsersEntity).filter(UsersEntity.username == username).first()
        return user
    
    def get_user_by_id(self, user_id:int):
        user = self.session.query(UsersEntity).filter(UsersEntity.id == user_id).first()
        return user
    
    def validate_user(self, username: str):
        user = self.session.query(UsersEntity).filter(UsersEntity.username == username).first()
        return user