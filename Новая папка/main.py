from items import Item, Weapon, Armor, Amulet, Inventory


def main():
    print("=== РЕЄСТР ГІЛЬДІЇ ГЕРОЇВ ===")

    inventory = Inventory()

    # Сюди додайте об'єкти нових класів
    sword = Weapon("Сталевий меч", 3.5, 15)
    shield_armor = Armor("Пластинчаста броня", 8.0, 20)
    cloak_armor = Armor("Кольчужний плащ", 4.5, 12)
    mana_amulet = Amulet("Амулет бурі", 0.5, 25)
    potion = Item("Зілля лікування", 0.4)

    inventory.add_item(sword)
    inventory.add_item(shield_armor)
    inventory.add_item(cloak_armor)
    inventory.add_item(mana_amulet)
    inventory.add_item(potion)

    print("Усі предмети в інвентарі:")
    inventory.show_items()

    armors = inventory.get_armors()
    print("Предмети броні (Armor):")
    for armor in armors:
        print(f"- {armor}")


if __name__ == "__main__":
    main()