from fastapi import FastAPI
from app.api.v1.menu import router as menus_router
from app.core.config import settings
from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Mở cửa hàng")
    yield
    print("Đóng của hàng")
app = FastAPI(lifespan=lifespan)
app.include_router(menus_router)


@app.get("/healthz")
def test():
    return {
        'status': "ok"
    }
