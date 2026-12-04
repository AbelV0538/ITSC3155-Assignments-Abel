### Data ###

recipes = {
    "small": {
        "ingredients": {
            "bread": 2,  ## slice
            "ham": 4,  ## slice
            "cheese": 4,  ## ounces
        },
        "cost": 1.75,
    },
    "medium": {
        "ingredients": {
            "bread": 4,  ## slice
            "ham": 6,  ## slice
            "cheese": 8,  ## ounces
        },
        "cost": 3.25,
    },
    "large": {
        "ingredients": {
            "bread": 6,  ## slice
            "ham": 8,  ## slice
            "cheese": 12,  ## ounces
        },
        "cost": 5.5,
    }
}

resources = {
    "bread": 12,  ## slice
    "ham": 18,  ## slice
    "cheese": 24,  ## ounces
}


### Complete functions ###

class SandwichMachine:

    def __init__(self, machine_resources):
        """Receives resources as input.
           Hint: bind input variable to self variable"""
        self.machine_resources = machine_resources
        self.missing_resource = None
        self.total = 0

    def check_resources(self, ingredients):
        """Returns True when order can be made, False if ingredients are insufficient."""
        for item, amount in ingredients.items():
            if self.machine_resources[item] < amount:
                self.missing_resource = item
                return False
        return True
    
    def process_coins(self):
        """Returns the total calculated from coins inserted.
           Hint: include input() function here, e.g. input("how many quarters?: ")"""
        print("Please insert coins.")
        large_dollars = int(input("How many large dollars?: "))
        half_dollars = int(input("How many half dollars?: "))
        quarters = int(input("How many quarters?: "))
        nickels = int(input("How many nickels?: "))
        total = large_dollars + 0.5 * half_dollars + 0.25 * quarters + 0.05 * nickels
        return round(total, 2)

    def transaction_result(self, coins, cost):
        """Return True when the payment is accepted, or False if money is insufficient.
           Hint: use the output of process_coins() function for cost input"""
        if coins < cost:
            return False
        self.total += cost
        return True


    def make_sandwich(self, sandwich_size, order_ingredients):
        """Deduct the required ingredients from the resources.
           Hint: no output"""
        for item, amount in order_ingredients.items():
            self.machine_resources[item] -= amount


### Make an instance of SandwichMachine class and write the rest of the codes ###

def main():
    my_SandwhichMachine = SandwichMachine(resources)
    while True:
        size = input("What would you like? (small/ medium/ large/ off/ report): ").strip().lower()
        if size == "off":
            break
        elif size == "report":
            for item, amount in my_SandwhichMachine.machine_resources.items():
                print(f"{item}: {amount}")
            print(f"Money: ${my_SandwhichMachine.total:.2f}")
        elif size in recipes:
            ingredients = recipes[size]["ingredients"]
            cost = recipes[size]["cost"]
            if not my_SandwhichMachine.check_resources(ingredients):
                print(f"Sorry, there is not enough {my_SandwhichMachine.missing_resource}.")
                continue
            print(f"That will be ${cost:.2f}.")
            coins = my_SandwhichMachine.process_coins()
            if my_SandwhichMachine.transaction_result(coins, cost):
                change = round(coins - cost, 2)
                if change > 0:
                    print(f"Here is ${change:.2f} in change.")
                my_SandwhichMachine.make_sandwich(size, ingredients)
                print(f"{size.capitalize()} sandwich is ready. Enjoy!")
            else:
                print("Sorry, that's not enough money. Money refunded.")
        else:
            print("Invalid choice, please try again.")

    print("Bye")






main()
