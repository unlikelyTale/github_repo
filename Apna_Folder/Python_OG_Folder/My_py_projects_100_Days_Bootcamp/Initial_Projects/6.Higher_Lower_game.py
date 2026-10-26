import random
import os
import My_py_projects_100_Days_Bootcamp.Initial_Projects.higher_lower_game_logo as hlgl
import My_py_projects_100_Days_Bootcamp.Initial_Projects.higher_lower_game_data as hlgd

print(hlgl.logo)

# to_be_continue = True
choices_done_already = []
score = 0
while True:
    print(hlgl.logo)
    if score != 0:
        print(f"You won. Your current score is : {score}")
    if len(choices_done_already) == 0:
        data_dict_index_A = random.randint(0, len(hlgd.data) - 1)
    else:
        data_dict_index_A = choices_done_already.pop()

    name_A = hlgd.data[data_dict_index_A]["name"]
    desc_A = hlgd.data[data_dict_index_A]["description"]
    country_A = hlgd.data[data_dict_index_A]["country"]
    a_or_an = "an" if desc_A[0] in ["A", "E", "I", "O", "U"] else '\b' if desc_A[0] in [
        "0", "1", "2", "3", "4", "5", "6", "7", "8", "9"] else 'a'
    # general pattern of one-liner -> value = result1 if cond1 else result2 if cond2 else result3
    print("Comapre A: ", end="")
    print(f"{name_A}, {a_or_an} {desc_A}, from {country_A}")

    choices_done_already.append(data_dict_index_A)

    print(hlgl.vs)

    data_dict_index_B = random.randint(0, len(hlgd.data) - 1)
    while data_dict_index_B in choices_done_already:
        data_dict_index_B = random.randint(0, len(hlgd.data) - 1)

    name_B = hlgd.data[data_dict_index_B]["name"]
    desc_B = hlgd.data[data_dict_index_B]["description"]
    country_B = hlgd.data[data_dict_index_B]["country"]
    a_or_an = "an" if desc_B[0] in ["A", "E", "I", "O", "U"] else '\b' if desc_B[0] in [
        "0", "1", "2", "3", "4", "5", "6", "7", "8", "9"] else 'a'
    # general pattern of one-liner -> value = result1 if cond1 else result2 if cond2 else result3
    print("Comapre B: ", end="")
    print(f"{name_B}, {a_or_an} {desc_B}, from {country_B}")

    choices_done_already.append(data_dict_index_B)

    contestants = {'A': data_dict_index_A, 'B': data_dict_index_B}
    guess = input("Your Pick : ")
    guess_score = hlgd.data[contestants.pop(guess)]["follower_count"]
    other_score = hlgd.data[[
        value for value in contestants.values()][0]]["follower_count"]
    if guess_score < other_score:

        print(hlgl.logo)
        print("Game Over")
        print(f"Your final score is : {score}")
        break

    score += 1
    os.system("clear")
