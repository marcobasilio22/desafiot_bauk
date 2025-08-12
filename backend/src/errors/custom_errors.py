from errors import EDYException

# ---------------------
# REUSABLE GENERICS
# ---------------------

class GenericCreationError(EDYException):
    def __init__(self, entity: str, http_status: int = 400):
        code = "EM000002"
        title = f"Error Creating {entity.title()}"
        description = f"Error creating {entity.title()}"
        translation = f"Erro ao criar o {entity.title()}"
        super().__init__(title, code, http_status, description, translation)

class GenericNotFound(EDYException):
    def __init__(self, entity: str, reference = None, http_status: int = 404):
        code = "EM000003"
        title = f"Not Found {entity.title()}"
        description = f"Not found {entity.title()}: {reference}"
        translation = f"{entity.title()} não localizado: {reference}"
        super().__init__(title, code, http_status, description, translation)
        
# ---------------------
# EXCEPTION WITHOUT SPECIFIC ENTITY
# ---------------------

class LoginError(EDYException):
    def __init__(self, email: str, password: str, http_status: int = 400):
        code = "MS000008"
        title = "Login Error"
        description = f"Unable to validate login with these credentials: email: {email} | password: {password} "
        translation = f"Não é possível validar o login com essas credenciais: email: {email} | password: {password}"
        super().__init__(title, code, http_status, description, translation)

class UserAlreadyExists(EDYException):
    def __init__(self, username: str, http_status: int = 409):
        code = "MS000009"
        title = "User Already Exists"
        description = f"This username already exists: {username} "
        translation = f"Este usuario ja existe: {username}"
        super().__init__(title, code, http_status, description, translation)

class TransferToSameAccount(EDYException):
    def __init__(self, origin_id: int, target_id: int, http_status: int = 400):
        code = "MS0000010"
        title = "User Already Exists"
        description = f"It is not possible to transfer to the same account: origin_id {origin_id} | target_id: {target_id}"
        translation = f"Não é possível transferir para a mesma conta: origin_id {origin_id} | target_id: {target_id}"
        super().__init__(title, code, http_status, description, translation)

class InsufficientBalance(EDYException):
    def __init__(self, balance, value , http_status: int = 400):
        code = "MS0000011"
        title = "Insufficient Balance"
        description = f"Balance lower than the transfer amount: balance {balance} | value: {value}"
        translation = f"Saldo menor que o valor da transferência: balance {balance} | value: {value}"
        super().__init__(title, code, http_status, description, translation)

class TransactionError(EDYException):
    def __init__(self, origin_id: int, target_id: int, http_status: int = 400):
        code = "MS0000012"
        title = "Transaction Error"
        description = f"Error in transaction. origin_id {origin_id} | target_id: {target_id}"
        translation = f"Erro na transferencia: origin_id {origin_id} | target_id: {target_id}"
        super().__init__(title, code, http_status, description, translation)

class TransactionHistoryError(EDYException):
    def __init__(self, user_id: int, http_status: int = 404):
        code = "MS0000012"
        title = "Transaction History Error"
        description = f"Error retrieving this user's transaction history: user_id :{user_id}"
        translation = f"Erro ao recuperar o histórico de transações deste usuário: user_id: {user_id}"
        super().__init__(title, code, http_status, description, translation)

class NotFoundCashIn(EDYException):
    def __init__(self, user_id: int, http_status: int = 404):
        code = "MS0000013"
        title = "Transaction History Error"
        description = f"There is no record of any cash-in in this account:{user_id}"
        translation = f"Não há registro de qualquer cash-in nesta conta: {user_id}"
        super().__init__(title, code, http_status, description, translation)

class NotFoundCashOut(EDYException):
    def __init__(self, user_id: int, http_status: int = 404):
        code = "MS0000014"
        title = "Transaction History Error"
        description = f"There is no record of any cash-out in this account:{user_id}"
        translation = f"Não há registro de qualquer cash-out nesta conta: {user_id}"
        super().__init__(title, code, http_status, description, translation)