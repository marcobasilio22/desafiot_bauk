from fastapi import Depends
from core.connection import get_session
from utils.context import Context
from sqlalchemy.orm import Session
from uuid import uuid4

def get_context(db: Session = Depends(get_session)) -> Context:
        context = Context(global_trace_id=str(uuid4()))
        context.add_session(db)
        return context
