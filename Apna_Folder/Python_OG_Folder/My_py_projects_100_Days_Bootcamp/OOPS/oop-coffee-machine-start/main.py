from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

is_on = True
my_menu = Menu()
my_offee_maker = CoffeeMaker()
my_money_machine = MoneyMachine()
print(my_menu.menu[0])

# while is_on:
choice = input(f"What is your Choice : {my_menu.get_items()} : ")
if choice.lower() == 'report':
    my_money_machine.report()
    my_offee_maker.report()
elif choice.lower() == 'off':
    is_on = False
else:
    drink = my_menu.find_drink(choice)
    if my_offee_maker.is_resource_sufficient(drink):
        my_money_machine.make_payment()
        my_offee_maker.make_coffee(drink)
