class UsersSchema:
    schema = {
        "$schema": "http://json-schema.org/draft-07/schema#",
        "title": "UserCreateSchema",
        "type": "object",
        "properties": {
            "username": {
                "type": "string",
                "minLength": 3,
            },
            "password": {
                "type": "string",
                "minLength": 8,
                "pattern": "^(?=.*[A-Z])(?=.*\\d).+$"
            }
        },
        "required": ["username", "password"],
        "additionalProperties": False
    }

class ValidateUserSchema:
    schema = {
    "$schema": "http://json-schema.org/draft-07/schema#",
    "title": "ValidateUserSchema",
    "type": "object",
    "properties": {
        "username": {
        "type": "string",
        },
        "password": {
        "type": "string",
        }
    },
    "required": ["username", "password"],
    "additionalProperties": False
    }