'''
1 == Rock
0 == paper
-1 == Scissors
'''

import random 

computer = random.choice([1,0,-1])             # computer ki choice lega
you = (input("Enter your Choice: "))           # User se input lega

youDict = {  'r':1,  'p':0,  's':-1  }         # r,p,s ko computer ki choice se milayega
reverseDict = {  1:'Rock',  0:'Paper',  -1:'Scissors'  }        # 
for_computer = youDict[you]


if you not in youDict:
    print("Invalid syntax, use only r, p or s")
    exit()


print(f"You Chose {reverseDict[for_computer]}\n Computer Chose {reverseDict[computer]}")          # print karega user aur computer ki choice

if(computer == for_computer):
    print("it's draw.")            # This is called Nested ifelse statement
else:
    if(computer == 1 and for_computer == 0):
        print("You Win! ")

    elif(computer == 1 and for_computer == -1):
        print("You Lose!")

    elif(computer == 0 and for_computer == 1):
        print("You Lose! ")

    elif(computer == 0 and for_computer == -1):
        print("You Win!")

    elif(computer == -1 and for_computer == 1):
        print("You Win! ")

    elif(computer == -1 and for_computer == 0):
        print("You Lose!")

    else:
        print('Somthing went Wrong...')



