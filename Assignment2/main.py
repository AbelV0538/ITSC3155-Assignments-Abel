import data
from sandwich_maker import SandwichMaker
from cashier import Cashier


# Make an instance of other classes here
resources = data.resources
recipes = data.recipes
sandwich_maker_instance = SandwichMaker(resources)
cashier_instance = Cashier()


def main():
    while True:
        size = input("What would you like? (small/ medium/ large/ off/ report): ").strip().lower()
        if size == "off":
            break
        elif size == "report":
            for item, amount in sandwich_maker_instance.machine_resources.items():
                print(f"{item}: {amount}")
            print(f"Money: ${cashier_instance.total:.2f}")
        elif size in recipes:
            ingredients = recipes[size]["ingredients"]
            cost = recipes[size]["cost"]
            if not sandwich_maker_instance.check_resources(ingredients):
                print(f"Sorry, there is not enough {sandwich_maker_instance.missing_resource}.")
                continue
            print(f"That will be ${cost:.2f}.")
            coins = cashier_instance.process_coins()
            if cashier_instance.transaction_result(coins, cost):
                sandwich_maker_instance.make_sandwich(size, ingredients)
        else:
            print("Invalid choice, please try again.")

    print("Bye")


if __name__=="__main__":
    main()
