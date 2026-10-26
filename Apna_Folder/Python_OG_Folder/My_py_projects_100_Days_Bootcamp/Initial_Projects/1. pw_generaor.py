import string
import random

lowercase = list(string.ascii_lowercase)  # all 26 letters
digits = list(string.digits)  # '0123456789'[1:] → '1' to '9'
symbols = ["!", "@", "#", "$", "%", "&"]

random_choice = ["lowercase", "digits", "symbols"]

size_of_pw = int(input("Enter size of password : "))
size_of_symbols = int(input("Enter no. of symbols you want : "))
size_of_letters = int(input("Enter no. of letters you want : "))

if (size_of_symbols + size_of_letters) > size_of_pw:
    print("Invalid size of symbols and letters")
else:
    size_of_digits = size_of_pw - (size_of_symbols + size_of_letters)

    cntr_of_symbols = 0
    cntr_of_letters = 0
    cntr_of_digits = 0

    pw = ""
    while len(pw) < size_of_pw:
        choice = random_choice[random.randint(0, 2)]
        if choice == "lowercase" and cntr_of_letters < size_of_letters:
            pw = pw + lowercase[random.randint(0, len(lowercase) - 1)]
            cntr_of_letters += 1
        elif choice == "symbols" and cntr_of_symbols < size_of_symbols:
            pw = pw + symbols[random.randint(0, len(symbols) - 1)]
            cntr_of_symbols += 1
        elif choice == "digits" and cntr_of_digits < size_of_digits:
            pw = pw + digits[random.randint(0, len(digits) - 1)]
            cntr_of_digits += 1

    print(pw)
