'''
1 for snake
-1 for water
0 for gun
'''

import random
computer = random.choice([-1,1,0])
youstr = input("Enter your choice: ")
youDict = {'s':1,'w':-1,'g':0}
reverseDict = {1 :'Snake',-1 :'Water',0:'Gun'}

you = youDict[youstr]

print(f"You chose {reverseDict[you]}\nComputer chose {reverseDict[computer]}")

if(computer == you):
    print("It's Draw..")
else:
    if(computer == -1 and you == 1):
        print("You Win!")

    elif(computer == -1 and you == 0):
        print("You Lose!")

    elif(computer == 1 and you == -1):
        print("You Lose!")

    elif(computer == 1 and you == 0):
        print("You Win!")

    elif(computer == 0 and you == -1):
        print("You Win!")
        
    elif(computer == 0 and you == 1):
        print("You Lose!")

    else:
        print("Somthing went wrong..")


    # The below logic is written on basis of (computer - you)
    
#  if((computer - you) == -2 or (computer - you) == 1):         # This is short logic that works same as above code.
#         print("You Win!")                                     # Not recommended because only you know what happen.
#     else:                                                     # you have to use more and more comments to describe.
#         print("You lose")
