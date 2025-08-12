from models import UsersEntity
from typing import List

class UsersDTO:
    @staticmethod
    def to_creation_dto(user: UsersEntity) -> dict:
        user_dto = {
            "id": user.id,
            "username": user.username
        }
        return user_dto
    
    @staticmethod
    def to_update_dto(user: UsersEntity) -> dict:
        return {
            "name": user.name,
            "email": user.email,
            "birth_day": user.birth_day,
            "position": user.position.enumerator,
            "role": user.role.enumerator,
            "password": user.password_hash
        }
    
    @staticmethod
    def to_detail_dto(user: UsersEntity) -> dict:
        return {
            "id": user.id,
            "user_key": user.user_key,
            "name": user.name,
            "email": user.email,
            "rg": user.rg,
            "cpf": user.cpf,
            "birth_date": user.birth_day,
            "position": user.position.enumerator if user.position else None,
            "role": user.role.enumerator if user.role else None,
        }
    
    @staticmethod
    def to_validate_login_dto(user: UsersEntity, token):
        return {
            "username": user.username,
            "token": token
        }
    
    @staticmethod
    def get_list_dto(users: List[UsersEntity]) -> List[dict]:
        return [UsersDTO.to_detail_dto(user) for user in users]