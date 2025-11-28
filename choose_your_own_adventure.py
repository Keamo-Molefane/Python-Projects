name = input("Type your name: ")
print("Welcome", name, "to this adventure!")

answer = input("You are on a dirt road and it has come to an end. Do you go left or right? ").lower()

if answer == "left":
    answer = input("You come to a river, you can walk around it or swim across, what do you do? Type walk to walk around it, or swim ro swim across: ").lower()

    if answer == "swim":
        print("You swam across and were eaten by an alligator.")

    elif answer == "walk":
        print("You walked for many miles, ran out of water, and died of dehydration.")
    else:
        print("Not a valid option. You lose.")

elif answer == "right":
    answer = input("You come to a bridge that looks wobbly, do you want to cross or go back? (cross/back): ").lower()

    if answer == "cross":
        answer = input("You walk across and your foot gets stuck in one of the holes. Do you wiggle it out or wait till someone walks by? (wiggle/wait): ").lower()
        
        if answer == "wiggle":
                print("You wiggled your foot too much and slipped even further.")
        elif answer == "wait":
            print("You waited for 5 hours but someone walked by and helped you out eventually :)")
        else:
            print("Not a valid option. You lose.")

    elif answer == "back":
        answer = input("You turn around and come across two paths, one that looks dingy and the other looks sae, which do you choose? (dingy/safe): ").lower()

        if answer == "dingy":
            print("You get to a cabin and find a place to rest for the night.")
        elif answer == "safe":
            print("You get chased by a crazy man and roll down a cliff.")
        else:
            print("Not a valid option. You lose.")
    else:
        print("Not a valid option. You lose.")
else:
    print("Not a valid option. You lose.")

print("Thank you",name,"for participating!!!")