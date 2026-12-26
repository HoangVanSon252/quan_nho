from pydantic import BaseModel, Field


class MenuItemIn(BaseModel):
    name: str = Field(min_length=1)
    price: int = Field(gt=0)


class MenuItemOut(MenuItemIn):
    id: int
