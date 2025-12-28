import random
x = int((input("Enter Your Answer, 1 = Rock, 2 = Paper, 3 = Scissors: ")))
y = random.randrange(1, 4)
def human():
    if y == 1 and x == 2:
        print("You Win, Ai chose Rock") 
    elif y == 2 and x == 3:
        print("You Win, Ai chose Paper")
    elif y == 3 and x == 1:
        print("You Win, AI chose Scissors")
    elif y == 1 and x == 3:
        print("You lose, Ai chose Rock")
    elif y == 2 and x == 1:
        print("You lose, Ai chose Paper")
    elif y == 3 and x == 2:
        print("You lose, Ai chose Scissors")
    elif y == x:
        print("Its a Tie")
    else:
        print("error")


human()
print(x)
print(y)

