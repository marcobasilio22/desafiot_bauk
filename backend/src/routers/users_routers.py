from fastapi import APIRouter, Request, Depends
from controllers import UsersController
from dtos import UsersDTO
from schemas import UsersSchema, ValidateUserSchema
from utils import validate_json_schema, get_context
from utils.context import Context

router = APIRouter()

@router.post("/create")
@validate_json_schema(UsersSchema.schema)
async def post_create(
    request: Request,
    schema: dict,
    context: Context = Depends(get_context),
):
    controller = UsersController(context)
    create_user = controller.create_user(schema=schema)
    return UsersDTO.to_creation_dto(create_user)

@router.post("/validate_credentials")
@validate_json_schema(ValidateUserSchema.schema)
async def post_validate_login(
    request: Request,
    schema: dict,
    context: Context = Depends(get_context)
):
    controller = UsersController(context)
    validation, token = controller.validate_login(schema=schema)
    return UsersDTO.to_validate_login_dto(validation, token) 
