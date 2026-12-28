from fastapi import FastAPI
from app.api.v1.menu import router as menus_router
app = FastAPI()
app.include_router(menus_router)


@app.get("/healthz")
def test():
    return {
        'status': "ok"
    }
