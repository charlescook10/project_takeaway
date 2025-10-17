import os
from dotenv import load_dotenv
from vonage import Auth, Vonage
from vonage_sms import SmsMessage

load_dotenv()

class Order:
    def __init__(self, menu):
        # Parameters:
        #   menu: instance of the Menu class
        # Side-effects:
        #   Sets an empty order list as a property of the self object
        #   Sets menu property of the self object
        self._menu = menu
        self._order = []

    def add_to_order(self, name, quantity):
        # Parameters:
        #   name: string representing the name of a dish
        #   quantity: int representing the amount of dishes user wants to order
        # Side-effects:
        #   adds the dish and quantity to the order list property of the self object
        dish = self._menu.get_dish(name)
        self._order.append({"dish": dish, "quantity": quantity})

    def show_order(self):
        # Returns:
        #   a receipt of order with grand total
        total_price = 0
        for dish in self._order:
            total_price += (dish["dish"].price * dish["quantity"])
        return {"dishes": self._order, "total_price": total_price}

    def order(self):
        # Side-effects:
        #   sends a sms to user confirming order
        client = Vonage(Auth(api_key=os.getenv("VONAGE_KEY"), api_secret=os.getenv("VONAGE_SECRET_KEY")))
        
        message = SmsMessage(
            from_="Takeaway Project",
            to=os.getenv("PHONE_NUMBER"),
            text="Your order is on it's way!",
        )
        response = client.sms.send(message)

        if response.messages[0].status == "0":
            return("Message sent successfully.")
        else:
            return(f"Message failed with error: {response['messages'][0]['error-text']}")
