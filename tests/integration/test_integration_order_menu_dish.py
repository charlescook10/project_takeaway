from lib.menu import Menu
from lib.order import Order
from lib.dish import Dish

"""
order initiates correctly
"""
def test_order_initates():
    menu = Menu()

    order = Order(menu)

    assert order._menu == menu
    assert order._order == []

"""
order #add_to_order adds dish to order with correct quantity
"""
def test_adds_dish_to_order_with_quantity():
    pizza = Dish("Pizza", 900)

    menu = Menu()

    menu.add_dish(pizza)

    order = Order(menu)

    order.add_to_order("Pizza", 2)

    assert order._order == [{"dish": pizza, "quantity": 2}]

"""
order #show_order returns a dictionary with dishes and total price 
"""
def test_show_order_shows_dishes_ordered_with_total_price():
    pizza = Dish("Pizza", 900)

    menu = Menu()

    menu.add_dish(pizza)

    order = Order(menu)

    order.add_to_order("Pizza", 2)

    assert order.show_order() == {"dishes": 
            [{"dish": pizza,
            "quantity": 2}],
            "total_price": 1800
        }

"""
order #order sends a sms to the use confirming order
"""
def test_order_sends_sms_and_success_message_if_successful():
    pizza = Dish("Pizza", 900)

    menu = Menu()

    menu.add_dish(pizza)

    order = Order(menu)

    order.add_to_order("Pizza", 2)

    assert order.order() == "Message sent successfully."