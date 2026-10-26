import os
print("Welcome to Auction Game")

bid_map = {}

should_continue = True

while should_continue:
    name = input("Whats your name : ")
    bid = int(input("Whats your bid "))

    bid_map[name] = bid

    cont = input("Do you wish to continue : YES/NO ")
    if cont.lower() == 'no':
        should_continue = False
    os.system('clear')

max_bid = 0
max_bid_person = ''
for name in bid_map:
    if bid_map[name] > max_bid:
        max_bid = bid_map[name]
        max_bid_person = name

print(f"The winner of Auction is {max_bid_person} with bid amount of {max_bid}")