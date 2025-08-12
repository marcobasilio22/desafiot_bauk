from fastapi import Request
from fastapi.responses import JSONResponse
from routers import (
    users_routers,
    accounts_routers,
    transactions_routers
)
from middleware import create_app
from errors import EDYException
import uvicorn

class Application:
    def __init__(self):
        self.app = create_app()

        self.register_exception_handlers()
        self.register_routers()

    def register_exception_handlers(self):
        @self.app.exception_handler(EDYException)
        async def edy_exception_handler(request: Request, exc: EDYException):
            return JSONResponse(
                status_code=exc.http_status,
                content={
                    "code": exc.code,
                    "title": exc.title,
                    "description": exc.description,
                    "translation": exc.translation,
                },
            )

    def register_routers(self):
        users_router = users_routers.router
        self.app.include_router(users_router, prefix="/users", tags=["Users"])

        accounts_router = accounts_routers.router
        self.app.include_router(accounts_router, prefix="/accounts", tags=["Users"])

        transactions_router = transactions_routers.router
        self.app.include_router(transactions_router, prefix="/transactions", tags=["Transactions"])
        
    def get_app(self):
        return self.app

app_instance = Application()
app = app_instance.get_app()

if __name__ == "__main__":
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)
