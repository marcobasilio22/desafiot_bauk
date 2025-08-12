from fastapi import APIRouter, Request, Depends, Query
from controllers import TransactionsController
from dtos import TransactionsDTO
from schemas import TransactionSchema
from utils import validate_json_schema, get_context, get_current_user
from utils.context import Context
from datetime import date

router = APIRouter()

@validate_json_schema(TransactionSchema.schema)
@router.post("/transaction")
async def transaction(
    request: Request,
    schema: dict,
    context: Context = Depends(get_context),
    current_user: dict = Depends(get_current_user)
):
    controller = TransactionsController(context)
    transaction = controller.transaction(current_user["user_id"], schema)
    return TransactionsDTO.to_create_dto(transaction)

@router.get("/transaction_history")
async def get_transaction_history(
    request: Request,
    context: Context = Depends(get_context),
    current_user: dict = Depends(get_current_user),
    start_date: date | None = Query(None),
    end_date: date | None = Query(None),
    transaction_type: str | None = Query(None),
):
    controller = TransactionsController(context)
    transactions = controller.get_transaction_history(
        user_id=current_user["user_id"],
        start_date=start_date,
        end_date=end_date,
        transaction_type=transaction_type
    )
    return TransactionsDTO.get_list_dto(transactions, current_user["user_id"])
