import random
words = ['balloon','moist','banana']
choice = random.choice(words)
print(choice)

word = ''
for i in choice:
    word += '_'                  ## TO build strings from scratch
print("Your word is : ")
print(word)


lives = 5
while lives != 0 and word != choice:
    guess = input("Your guess is : ")
    if guess in choice:
        #display = ''
        word = list(word)          
        choice = list(choice)
        for i in range(0,len(choice)):
            if choice[i] == guess:
                word[i] = guess
        word = ''.join(word)
        choice = ''.join(choice)
        print(word)

    else:
        lives -= 1
        print(f"You have {lives} lives remanining to guess correct word.")

if lives == 0:
    print("You Lost")

if word == choice:
    print("You Won")
    print("The word is : ", word)
