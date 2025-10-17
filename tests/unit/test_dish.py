from lib.dish import Dish

"""
Dish initiates correctly
"""
def test_dish_initiates():
    cheese_burger = Dish("Cheese Burger", 900)
    assert cheese_burger.dish == "Cheese Burger"
    assert cheese_burger.price == 900