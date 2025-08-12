from fastapi import HTTPException
from functools import wraps
from jsonschema import validate, ValidationError

def validate_json_schema(schema):
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            request = None
            for arg in args:
                if hasattr(arg, "json"):
                    request = arg
                    break
            if not request:
                request = kwargs.get("request")

            if not request:
                raise HTTPException(status_code=400, detail="Missing request")

            try:
                body = await request.json()
            except Exception:
                raise HTTPException(status_code=400, detail="Invalid JSON")

            try:
                validate(instance=body, schema=schema)
            except ValidationError as e:
                raise HTTPException(status_code=422, detail=e.message)

            if "schema" in kwargs:
                return await func(*args, **kwargs)
            else:
                return await func(schema=body, *args, **kwargs)

        return wrapper
    return decorator
