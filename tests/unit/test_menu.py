from lib.menu import Menu
from unittest.mock import Mock

"""
Menu initiates correctly with empty dishes
"""
def test_menu_initaties():
    menu = Menu()
    assert menu.show_menu() == []

"""
Menu adds mock dish to dishes property using #add_dish
"""
def test_adds_mock_dish_to_menu():
    menu = Menu()

    mock_dish = Mock()

    menu.add_dish(mock_dish)

    assert menu.show_menu() == [mock_dish]

"""
Menu adds multiple mock dishes to dishes property using #add_dish
"""
def test_adds_2_mock_dishes_to_menu():
    menu = Menu()

    mock_dish = Mock()
    mock_dish2 = Mock()

    menu.add_dish(mock_dish)
    menu.add_dish(mock_dish2)

    assert menu.show_menu() == [mock_dish, mock_dish2]

"""
Menu gets mock_dish using using #get_dish
"""
def test_get_dish_returns_dish():
    menu = Menu()

    mock_dish = Mock()
    mock_dish2 = Mock()

    mock_dish.dish = "mock_dish"

    menu.add_dish(mock_dish)
    menu.add_dish(mock_dish2)

    assert menu.get_dish("mock_dish") == mock_dish