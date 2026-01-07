MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

# TODO 3. If 1 and then 2 is okay, then make the coffe and give either report or the drink itself depending on the user prompt.
# TODO 2. Calculate whether the money is enough and if so calculate cash to be refunded when the user is prompted a drink.
# TODO 1. Calculate whether the ingredients is enough and if so calculate left when the user is prompted a drink.

espresso_water = MENU["espresso"]["ingredients"]["water"]
espresso_coffee = MENU["espresso"]["ingredients"]["coffee"]
espresso_cost = MENU["espresso"]["cost"]
#
latte_water = MENU["latte"]["ingredients"]["water"]
latte_milk = MENU["latte"]["ingredients"]["milk"]
latte_coffee = MENU["latte"]["ingredients"]["coffee"]
latte_cost = MENU["latte"]["cost"]
#
cappuccino_water = MENU["cappuccino"]["ingredients"]["water"]
cappuccino_milk = MENU["cappuccino"]["ingredients"]["milk"]
cappuccino_coffee = MENU["cappuccino"]["ingredients"]["coffee"]
cappuccino_cost = MENU["cappuccino"]["cost"]
#
resources_water = resources["water"]
resources_milk = resources["milk"]
resources_coffee = resources["coffee"]
#
machine_money=0
#
def calculate_change():
    quarters = int(input("How many quarters?"))
    dimes = int(input("How many dimes?"))
    nickles = int(input("How many nickles?"))
    pennies = int(input("How many pennies?"))
    currency = 0.25*quarters + 0.10*dimes + 0.05*nickles + 0.01*pennies
    return currency
#
turn_off = False
while not turn_off:
          service_off = False
          while not service_off:
                    user = input("What would you like? (espresso/latte/cappuccino)").lower()
                    if user == "espresso":
                       if resources_water >= espresso_water and resources_coffee >= espresso_coffee:
                          print("Please insert coins.")
                          money_input = calculate_change()
                          if money_input >= espresso_cost:
                             money_change = money_input-espresso_cost
                             money_change = round(money_change,2)
                             print(f"Here is ${money_change}in change.")
                             print("Here is your espresso ☕ Enjoy!")
                             resources_water -= espresso_water
                             resources_coffee -= espresso_coffee
                             machine_money += espresso_cost
                          elif money_input < espresso_cost:
                               print("Sorry that's not enough money. Money refunded.")
                       elif resources_water < espresso_water:
                            print("Sorry there is not enough water.")
                            service_off = True
                       elif resources_coffee < espresso_coffee:
                            print("Sorry there is not enough coffee.")
                            service_off = True
                    elif user == "latte":
                       if resources_water >= latte_water and resources_milk >= latte_milk and resources_coffee >= latte_coffee:
                          print("Please insert coins.")
                          money_input = calculate_change()
                          if money_input >= latte_cost:
                             money_change = money_input - latte_cost
                             money_change = round(money_change, 2)
                             print(f"Here is ${money_change}in change.")
                             print("Here is your latte ☕ Enjoy!")
                             resources_water -= latte_water
                             resources_milk -= latte_milk
                             resources_coffee -= latte_coffee
                             machine_money += latte_cost
                          elif money_input < latte_cost:
                               print("Sorry that's not enough money. Money refunded.")
                       elif resources_water < latte_water:
                          print("Sorry there is not enough water.")
                          service_off = True
                       elif resources_milk < latte_milk:
                            print("Sorry there is not enough milk.")
                            service_off = True
                       elif resources_coffee < latte_coffee:
                            print("Sorry there is not enough coffee.")
                            service_off = True
                    elif user == "cappuccino":
                        if resources_water >= cappuccino_water and resources_milk >= cappuccino_milk and resources_coffee >= cappuccino_coffee:
                           print("Please insert coins.")
                           money_input = calculate_change()
                           if money_input >= cappuccino_cost:
                              money_change = money_input - cappuccino_cost
                              money_change = round(money_change, 2)
                              print(f"Here is ${money_change}in change.")
                              print("Here is your cappuccino ☕ Enjoy!")
                              resources_water -= cappuccino_water
                              resources_milk -= cappuccino_milk
                              resources_coffee -= cappuccino_coffee
                              machine_money += cappuccino_cost
                           elif money_input < cappuccino_cost:
                               print("Sorry that's not enough money. Money refunded.")
                        elif resources_water < cappuccino_water:
                            print("Sorry there is not enough water.")
                            service_off = True
                        elif resources_milk < cappuccino_milk:
                             print("Sorry there is not enough milk.")
                             service_off = True
                        elif resources_coffee < cappuccino_coffee:
                             print("Sorry there is not enough coffee.")
                             service_off = True
                    elif user == "report":
                         print(f"Water: {resources_water}ml")
                         print(f"Milk: {resources_milk}ml")
                         print(f"Coffee: {resources_coffee}g")
                         print(f"Money: ${machine_money}")
                    elif user == "turnoff":
                         service_off = True
                         turn_off = True