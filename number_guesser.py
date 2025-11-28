import random #loads the random module (built-in)

#r = random.randrange(-5, 11)
#print("r is -> "+str(r))

#p = random.randint(-5, 11)
#print("p is -> "+str(p))

top_of_range = input("Type a number: ")

if top_of_range.isdigit(): #we need to check if user's answer is a valid integer
    top_of_range = int(top_of_range) #when we receive answer, it will be stringified, so we want it to be an integer(conversion)
    
    if top_of_range <= 0:
        print("Please type a number larger than 0 next time.")
        quit()
else:
    print("Please type a number next time. ")
    quit()

random_number = random.randint(0,top_of_range)
guesses = 0

while True:
    guesses += 1
    user_guess = input("Make a guess: ")
    if user_guess.isdigit(): 
        user_guess = int(user_guess)
    else: 
        print("Please type a number next time. ")
        continue #brings us back to the top of the loop

    if user_guess == random_number:
        print("You got it!")
        break
    elif user_guess > random_number:
        print("You were above the number!")
    else:
        print("You were below the number!")

print("You got it in", guesses, "guesses")