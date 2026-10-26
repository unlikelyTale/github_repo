MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 10,
            "milk": 60,
        },
        "cost": 150
    },
    "latte": {
        "ingredients": {
            "water": 50,
            "coffee": 10,
            "milk": 35,
        },
        "cost": 250
    },
    "cappuccino": {
        "ingredients": {
            "water": 50,
            "coffee": 10,
            "milk": 45,
        },
        "cost": 350
    },

}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}


# todo - function to report resources
def report():
    for items in resources:
        print(f"{items} : {resources[items]}ml")
    print(f"Money : {profit}")

# todo - function to check if sufficient resources are available


def is_sufficient(ingredient):
    for item in resources:
        if resources[item] < ingredient[item]:
            print(f"There is not enough {item}")
            return False
    return True

# todo - function to calculate money user gave


def calc_money(five_rupee, ten_rupee, fifty_rupee, hundred_rupee):
    return ((five_rupee*5) + (ten_rupee*10) + (fifty_rupee*50) + (hundred_rupee*100))


def enjoy_your_drink(drink):
    for item in resources:
        resources[item] -= MENU[drink]["ingredients"][item]
    print(f"Here is your {drink}.Please enjoy")


profit = 0

# todo - Ask the user for input. Should be repeatable:
is_on = True
while is_on:
    choice = input("What would you like: espresso/latte/cappuccino : ")
    if choice.lower() == 'off':
        is_on = False
    elif choice.lower() == 'report':
        report()
    else:
        ingredient = MENU[choice]["ingredients"]
        if is_sufficient(ingredient):
            five_rupee = int(input("Number of five rupee coins :"))
            ten_rupee = int(input("Number of ten rupee notes :"))
            fifty_rupee = int(input("Number of fifty rupee notes :"))
            hundred_rupee = int(input("Number of hundred rupee notes :"))
            total_money = calc_money(
                five_rupee, ten_rupee, fifty_rupee, hundred_rupee)
            if total_money < MENU[choice]["cost"]:
                print(f"Sorry,that's not enough money.Money refunded")
            else:
                profit += MENU[choice]["cost"]
                print(
                    f'Here is {total_money - MENU[choice]["cost"]} rupees in change.')
                enjoy_your_drink(choice)
