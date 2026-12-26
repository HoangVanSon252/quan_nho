from fastapi import FastAPI, HTTPException
from app.schemas.menu import MenuItemIn, MenuItemOut
app = FastAPI()
menu = []


@app.get("/healthz")
def test():
    return {
        'status': "ok"
    }


@app.get("/menu")
def list_menu():
    return menu


@app.post("/menu", status_code=201)
def add_item(item: MenuItemIn):
    new_item = MenuItemOut(id=len(menu) + 1, name=item.name, price=item.price)
    for m in menu:
        if m.name == item.name:
            raise HTTPException(status_code=409, detail="Món đã có")
    menu.append(new_item)
    return new_item


@app.get("/menu/{item_id}")
def get_item(item_id: int):
    for m in menu:
        if item_id == m.id:
            return m
    raise HTTPException(status_code=404, detail="Không tìm thấy món")
