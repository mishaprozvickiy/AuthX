from router import router
from config import MISSING_TOKEN_EXCEPTION
from authx.exceptions import AuthXException
from fastapi import FastAPI, Request
from contextlib import asynccontextmanager
from dotenv import load_dotenv
import uvicorn

@asynccontextmanager
async def lifespan(api: FastAPI):
    yield

load_dotenv()
app = FastAPI(lifespan=lifespan)
app.include_router(router=router)

@app.exception_handler(AuthXException)
async def authx_exception_handler(request: Request, exception: AuthXException):
    raise MISSING_TOKEN_EXCEPTION

if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)