import random
playing = True
number =str(random.randint(0,9))

print("i will generate a radom number from 0 to 9 and guess ")
print("the game ends when u get 1 hero")
while playing:
    guess = input("do ur besyt")
    if number == guess:
        print("u got it")
        print("the number was " + number)
        break
    else:
        print("again")