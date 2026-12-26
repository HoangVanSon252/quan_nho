class MenuRepository:
    def __init__(self):
        self.items = []

    def get_all(self):
        return self.items

    def get_by_id(self, item_id):
        for m in self.items:
            if m.id == item_id:
                return m
        return None

    def add(self, item):
        self.items.append(item)
