print("welcome to my computer quiz!")

playing = input("Do you want to play? ")

if playing != "yes":
    quit()   

print("okey! Let's play")

answer = input("what does CPU stand for? ")

if answer == "central processing unit":
    print("correct")

else:
    print("incorrect!")
