import random 
the_rd = random.randint(1,100)
while "true" :
    the_guess = input("Enter the guess: ")
    the_guess = int(the_guess)
    if(the_guess > the_rd):
        print("Too high")
    elif the_guess< the_rd:
        print("Too low")
    else:
        print("You guessed it!")
        break

