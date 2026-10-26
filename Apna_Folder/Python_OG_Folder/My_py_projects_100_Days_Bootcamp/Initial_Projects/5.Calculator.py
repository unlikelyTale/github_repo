import os


def add(f_num, s_num):
    return f_num + s_num


def sub(f_num, s_num):
    return f_num - s_num


def multiply(f_num, s_num):
    return f_num * s_num


def division(f_num, s_num):
    return round(f_num / s_num, 2)


if __name__ == '__main__':

    print("Hi! Welcome to Calculator.")

    to_be_continue = True
    res = 0
    continuee = 'n'
    ops = {'+': add,
           '-': sub,
           '*': multiply,
           '/': division
           }

    while to_be_continue:

        if continuee.lower() == 'n':
            f_num = float(input("Input your first number : "))

        if continuee.lower() == 'y':
            f_num = res

        for operations in ops:
            print(operations)

        print('')

        operation = input("Select your operation : ")

        s_num = float(input("Input your next number : "))

        res = ops[operation](f_num, s_num)

        print(res)

        print(
            f"Do you wish to continue with {res} or start fresh or exit. Type Y or N or Exit")
        continuee = input()

        if continuee.lower() == 'n':
            os.system('clear')

        if continuee.lower() == 'exit':
            to_be_continue = False

# * Can also use recursive function to call itslef again under a specific condition to replace this while loop
