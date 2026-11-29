import random
secret = random.randint(1 , 50)
tries = 0
while True:
    guess = int(input("Guess a number"))
    tries += 1
    if guess < secret :
        print("Too low")
    elif guess > secret :
        print (" Too high")
    else:
     print(f"correct got it in {tries} tries.")