from fastapi import APIRouter, Depends
from app.repositories.menu import MenuRepository
from app.services.menu import MenuService, DuplicateNameError
from app.schemas.menu import MenuItemIn, MenuItemOut

from fastapi import HTTPException, status
router = APIRouter()
service = MenuService(MenuRepository())


def get_menu_service():
    return service


@router.get("/menu")
def list_menu(svc: MenuService = Depends(get_menu_service)):
    return svc.get_all()


@router.post("/menu", status_code=201)
def add_item(item: MenuItemIn, svc: MenuService = Depends(get_menu_service)):
    try:
        return svc.add(item)
    except DuplicateNameError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT, detail="Món đã có")


@router.get("/menu/{item_id}")
def get_item(item_id: int, svc: MenuService = Depends(get_menu_service)):
    m = svc.get_by_id(item_id)
    if m is None:
        raise HTTPException(status_code=404, detail="Không tìm thấy món")
    return m
