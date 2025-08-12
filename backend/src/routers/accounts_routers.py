from fastapi import APIRouter, Request, Depends
from controllers import AccountsController
from dtos import AccountDTO
from utils import get_context, get_current_user
from utils.context import Context

router = APIRouter()

@router.get("/get_balance")
async def get_balance(
    request: Request,
    context: Context = Depends(get_context),
    current_user: dict = Depends(get_current_user)
):
    controller = AccountsController(context)
    balance = controller.get_balance(current_user["user_id"])
    return AccountDTO.to_details_dto(balance)
