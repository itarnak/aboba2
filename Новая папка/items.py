class Item:
    def __init__(self, name, weight):
        self.name = name
        self.weight = weight

    def __str__(self):
        return f"{self.name} (вага: {self.weight})"


class Weapon(Item):
    def __init__(self, name, weight, damage):
        super().__init__(name, weight)
        self.damage = damage

    def __str__(self):
        return f"{self.name} (вага: {self.weight}, шкода: {self.damage})"


class Armor(Item):
    def __init__(self, name, weight, defense):
        super().__init__(name, weight)
        self.defense = defense

    def __str__(self):
        return f"{self.name} (вага: {self.weight}, захист: {self.defense})"


class Amulet(Item):
    def __init__(self, name, weight, magic_power):
        super().__init__(name, weight)
        self.magic_power = magic_power

    def __str__(self):
        return f"{self.name} (вага: {self.weight}, магічна сила: {self.magic_power})"


class Inventory:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def get_armors(self):
        return [item for item in self.items if isinstance(item, Armor)]

    def show_items(self):
        if not self.items:
            print("Інвентар порожній.")
            return
        for item in self.items:
            print(f"- {item}")