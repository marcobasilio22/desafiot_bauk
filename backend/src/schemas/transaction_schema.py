class TransactionSchema:
    schema = {
        "$schema": "http://json-schema.org/draft-07/schema#",
        "title": "TransactionSchema",
        "type": "object",
        "properties": {
            "destination_username": {
                "type": "string",
                "minLength": 3,
            },
            "value": {
                "type": "boolean"
            }
        },
        "required": ["destination_username", "value"],
        "additionalProperties": False
    }
