class Menu:
    def __init__(self):
        # Side-effects:
        #   Sets an empty dishes list as a property of the self object
        self._dishes = []

    def add_dish(self, dish):
        # Parameters:
        #   dish: instance of the Dish class
        # Side-effects:
        #   adds the dish to the dishes list property of the self object
        self._dishes.append(dish)
    
    def get_dish(self, name):
        # Parameters:
        #   name: string representing the name of a dish
        # Returns:
        #   a dish
        return [dish for dish in self._dishes if dish.dish == name][0]

    def show_menu(self):
        # Returns:
        #   a list of all the dishes
        return self._dishes[:]