print("Welcome to my computer quiz!!")

playing = input("Do you want to play? ")
#Add a space after, so user doesnt type immediately after ?

#if playing != "yes" and playing != "Yes": -> longer version
if playing.lower() != "yes":
    quit()

print("Okay!!! Let's play :)")
score = 0

#Question 1
answer = input("What does CPU stand for? ").lower()
if answer == "central processing unit":
    print("Correct!!")
    score += 1
    #score = score + 1
else:
    print("Incorrect!")

#Question 2
answer = input("What does RAM stand for? ").lower()
if answer == "random access memory":
    print("Correct!!")
    score += 1
else:
    print("Incorrect!")

#Question 3
answer = input("What do you call the physical parts of a computer? ").lower()
if answer == "hardware":
    print("Correct!!")
    score += 1
else:
    print("Incorrect!")

#Question 4
answer = input("How many MBs is 1GB? ")
if answer == "1024":
    print("Correct!!")
    score += 1
else:
    print("Incorrect!")

#Question 5
answer = input("What do you call the main circuit board? ").lower()
if answer == "motherboard":
    print("Correct!!")
    score += 1
else:
    print("Incorrect!")

print("You got " + str(score) + " questions correct!!")
print("You got " + str((score/5)*100) + "%!!")
