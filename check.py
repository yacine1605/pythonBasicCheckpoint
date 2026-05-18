import random 
the_rd = random.randint(1,100)
the_guess = input("Enter the guess: ")

thenumberd_guess = int(the_guess)
while thenumberd_guess != the_rd:
    if(thenumberd_guess > the_rd):
        print("Too high")
    else:
        print("Too low")
    the_guess = input("Enter the guess: ")
    thenumberd_guess = int(the_guess)

print("You guessed it!")


