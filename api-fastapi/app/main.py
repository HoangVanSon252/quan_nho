from fastapi import FastAPI, HTTPException, status
from app.schemas.menu import MenuItemIn, MenuItemOut
from app.repositories.menu import MenuRepository
from app.services.menu import MenuService, DuplicateNameError
app = FastAPI()
repo = MenuRepository()
service = MenuService(repo=repo)


@app.get("/healthz")
def test():
    return {
        'status': "ok"
    }


@app.get("/menu")
def list_menu():
    return repo.get_all()


@app.post("/menu", status_code=201)
def add_item(item: MenuItemIn):
    try:
        return service.add(item)
    except DuplicateNameError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT, detail="Món đã có")


@app.get("/menu/{item_id}")
def get_item(item_id: int):
    m = repo.get_by_id(item_id)
    if m is None:
        raise HTTPException(status_code=404, detail="Không tìm thấy món")
    return m
