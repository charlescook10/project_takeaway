# {{PROBLEM}} Multi-Class Planned Design Recipe

## 1. Describe the Problem

As a customer
So that I can check if I want to order something
I would like to see a list of dishes with prices.

As a customer
So that I can order the meal I want
I would like to be able to select some number of several available dishes.

As a customer
So that I can verify that my order is correct
I would like to see an itemised receipt with a grand total.

As a customer
So that I am reassured that my order will be delivered on time
I would like to receive a text such as "Thank you! Your order was placed and will be delivered before 18:52" after I have ordered.

### Nouns
Customer
Dishes(Food) with Prices
Meal
Order
Receipt with Grand Total
Text

### Verbs
Check
See a list
Select some number
Order
Verify order correct
Receive a text

## 2. Design the Class System

![Design](design.excalidraw.svg)

```python
@dataclass
class Dish:
    #dish: str
    #price: int

class Menu:
    def __init__(self):
        # Side-effects:
        #   Sets an empty dishes list as a property of the self object
        pass # No code here yet

    def add_dish(self, dish):
        # Parameters:
        #   dish: instance of the Dish class
        # Side-effects:
        #   adds the dish to the dishes list property of the self object
        pass # No code here yet
    
    def get_dish(self, name):
        # Parameters:
        #   name: string representing the name of a dish
        # Returns:
        #   a dish
        pass # No code here yet

    def show_menu(self):
        # Returns:
        #   a list of all the dishes
        pass # No code here yet

class Order:
    def __init__(self, menu):
        # Parameters:
        #   menu: instance of the Menu class
        # Side-effects:
        #   Sets an empty order list as a property of the self object
        #   Sets menu property of the self object
        pass # No code here yet

    def add_to_order(self, name, quantity):
        # Parameters:
        #   name: string representing the name of a dish
        #   quantity: int representing the amount of dishes user wants to order
        # Side-effects:
        #   adds the dish and quantity to the order list property of the self object
        pass # No code here yet

    def show_order(self):
        # Returns:
        #   a receipt of order with grand total
        pass # No code here yet

    def order(self):
        # Side-effects:
        #   sends a sms to user confirming order
        pass # No code here yet

```

## 3. Create Examples as Integration Tests

_Create examples of the classes being used together in different situations and
combinations that reflect the ways in which the system will be used._

```python
# Menu

"""
Menu adds dish to dishes property using #add_dish
"""
menu = Menu()

pasta = Dish("Pasta", 800)

menu.add_dish(pasta)

menu.show_menu() == [pasta]

"""
Menu adds multiple dishes to dishes property using #add_dish
"""
menu = Menu()

pizza = Dish("Pizza", 900)
pasta = Dish("Pasta", 800)

menu.add_dish(pizza)
menu.add_dish(pasta)

menu.show_menu() == [pizza, pasta]

"""
Menu gets dish using using #get_dish
"""
menu = Menu()

pizza = Dish("Pizza", 900)
pasta = Dish("Pasta", 800)

menu.add_dish(pizza)
menu.add_dish(pasta)

menu.get_dish("Pizza") == pizza


# Order
"""
order initiates correctly
"""
menu = Menu()

order = Order(menu)

order._menu == menu
order._order == []

"""
order #add_to_order adds dish to order with correct quantity
"""
pizza = Dish("Pizza", 900)

menu = Menu()

menu.add_dish(pizza)

order = Order(menu)

order.add_to_order("pizza", 2)

order._order == [{"dish": pizza, "quantity": 2}]

"""
order #show_order returns a dictionary with dishes and total price 
"""
pizza = Dish("Pizza", 900)

menu = Menu()

menu.add_dish(pizza)

order = Order(menu)

order.add_to_order("pizza", 2)

order.show_order == {"dishes": 
        [{"dish": pizza
        "quantity": 2}]
        "total_price": 1800
    }

"""
order #order sends a sms to the use confirming order
"""
pizza = Dish("Pizza", 900)

menu = Menu()

menu.add_dish(pizza)

order = Order(menu)

order.add_to_order("pizza", 2)

order.order() == #sms response
```

## 4. Create Examples as Unit Tests

_Create examples, where appropriate, of the behaviour of each relevant class at
a more granular level of detail._

```python
# Dish

"""
Dish initiates correctly
"""
cheese_burger = Dish("Cheese Burger", 900)
cheese_burger.dish == "Cheese Burger"
cheese_burger.price == 900

# Menu

"""
Menu initiates correctly with empty dishes
"""
menu = Menu()
menu.show_menu() == []

"""
Menu adds mock dish to dishes property using #add_dish
"""
menu = Menu()

mock_dish = Mock()

menu.add_dish(mock_dish)

menu.show_menu() == [mock_dish]

"""
Menu adds multiple mock dishes to dishes property using #add_dish
"""
menu = Menu()

mock_dish = Mock()
mock_dish2 = Mock()

menu.add_dish(mock_dish)
menu.add_dish(mock_dish2)

menu.show_menu() == [mock_dish, mock_dish2]

"""
Menu gets mock_dish using using #get_dish
"""
menu = Menu()

mock_dish = Mock()
mock_dish2 = Mock()

mock_dish.dish.return_value = "mock_dish"

menu.add_dish(mock_dish)
menu.add_dish(mock_dish2)

menu.get_dish("mock_dish") == mock_dish


# Order
"""
order initiates correctly
"""
mock_menu = Mock()

order = Order(mock_menu)

order._menu == mock_menu
order._order == []

"""
order #add_to_order adds dish to order with correct quantity
"""
mock_dish = Mock()

mock_menu = Mock()

mock_menu.get_dish.return_value = mock_dish

order = Order(mock_menu)

order.add_to_order("mock_dish", 2)

order._order == [{"dish": mock_dish, "quantity": 2}]

"""
order #show_order returns a dictionary with dishes and total price 
"""
mock_dish = Mock()

mock_menu = Mock()

mock_menu.get_dish.return_value = mock_dish

order = Order(mock_menu)

order.add_to_order("mock_dish", 2)

order.show_order == {"dishes": 
        [{"dish": mock_dish
        "quantity": 2}]
        "total_price": 1800
    }

"""
order #order sends a sms to the use confirming order
"""
mock_dish = Mock()

mock_menu = Mock()

mock_menu.get_dish.return_value = mock_dish

order = Order(mock_menu)

order.add_to_order("mock_dish", 2)

order.order() == #response
```

_Encode each example as a test. You can add to the above list as you go._

## 5. Implement the Behaviour

_After each test you write, follow the test-driving process of red, green,
refactor to implement the behaviour._
