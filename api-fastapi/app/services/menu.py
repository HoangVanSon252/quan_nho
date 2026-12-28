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

    def get_all(self):
        return self.repo.get_all()

    def get_by_id(self, item_id):
        return self.repo.get_by_id(item_id)
