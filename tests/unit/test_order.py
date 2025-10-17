from lib.order import Order
from unittest.mock import Mock, patch


"""
order initiates correctly
"""
def test_order_initates():
    mock_menu = Mock()

    order = Order(mock_menu)

    assert order._menu == mock_menu
    assert order._order == []

"""
order #add_to_order adds dish to order with correct quantity
"""
def test_add_to_order_adds_mock_dish_to_order_with_quantity():
    mock_dish = Mock()

    mock_menu = Mock()

    mock_menu.get_dish.return_value = mock_dish

    order = Order(mock_menu)

    order.add_to_order("mock_dish", 2)

    assert order._order == [{"dish": mock_dish, "quantity": 2}]

"""
order #show_order returns a dictionary with dishes and total price 
"""
def test_show_order_shows_order_with_total_price():
    mock_dish = Mock()
    
    mock_dish.price = 900

    mock_menu = Mock()

    mock_menu.get_dish.return_value = mock_dish

    order = Order(mock_menu)

    order.add_to_order("mock_dish", 2)

    assert order.show_order() == {
        "dishes":[{"dish": mock_dish, "quantity": 2}],
        "total_price": 1800
        }
