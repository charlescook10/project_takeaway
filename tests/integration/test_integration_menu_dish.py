from lib.menu import Menu
from lib.dish import Dish


"""
Menu adds dish to dishes property using #add_dish
"""
def test_menu_adds_dish():
    menu = Menu()

    pasta = Dish("Pasta", 800)

    menu.add_dish(pasta)

    assert menu.show_menu() == [pasta]

"""
Menu adds multiple dishes to dishes property using #add_dish
"""
def test_add_2_dishes_to_menu():
    menu = Menu()

    pizza = Dish("Pizza", 900)
    pasta = Dish("Pasta", 800)

    menu.add_dish(pizza)
    menu.add_dish(pasta)

    assert menu.show_menu() == [pizza, pasta]

"""
Menu gets dish using using #get_dish
"""
def test_get_dish_returns_correct_dish():
    menu = Menu()

    pizza = Dish("Pizza", 900)
    pasta = Dish("Pasta", 800)

    menu.add_dish(pizza)
    menu.add_dish(pasta)

    assert menu.get_dish("Pizza") == pizza