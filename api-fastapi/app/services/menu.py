from app.schemas.menu import MenuItemOut


class DuplicateNameError(Exception):
    pass


class MenuService:
    def __init__(self, repo):
        self.repo = repo

    def add(self, item):
        for m in self.repo.get_all():
            if m.name == item.name:
                raise DuplicateNameError()
        new_item = MenuItemOut(
            id=len(self.repo.get_all()) + 1, name=item.name, price=item.price)
        self.repo.add(new_item)
        return new_item
