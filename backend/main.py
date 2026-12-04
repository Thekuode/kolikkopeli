from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy.exc import OperationalError
from sqlalchemy.exc import TimeoutError as DatabaseTimeoutError

from routers import balance, roll


app = FastAPI(title="Kolikkopeli API")


@app.exception_handler(OperationalError)
@app.exception_handler(DatabaseTimeoutError)
def database_unavailable(
    _request: Request, _exc: OperationalError | DatabaseTimeoutError
):
    return JSONResponse(status_code=503, content={"detail": "Yhteyttä ei saatu"})

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(roll.router, prefix="/api")
app.include_router(balance.router, prefix="/api")


@app.get("/")
def root():
    return {"message": "Kolikkopeli API"}
