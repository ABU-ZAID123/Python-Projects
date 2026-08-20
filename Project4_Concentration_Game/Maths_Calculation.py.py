import random
import time

start = input("Press \"s\" to Start the Mind Training Game...\ns")

                                # Choose Difficulty level.

def correct_answer(num1, num2, operator): 
            
    print(f'Mind Training Game::')

    print(f'{num1} {operator} {num2}')

    print("Calculating Correct Answer...")
    time.sleep(3)

    if (operator == "+"):
        print("Correct Answer is = ", num1 + num2)

    elif (operator == "-"):
        print("Correct Answer is = ", num1 - num2)

    elif (operator == "*"):
        print("Correct Answer is = ", num1 * num2)

    elif (operator == "/"):    
        print("Correct Answer is = ", num1 / num2)

def easy_level():
    num1 = random.randint(1,10)
    num2 = random.randint(1,10)
    operator = random.choice(['+','-'])
    correct_answer(num1,num2, operator)

def midium_level():
    num1 = random.randint(1,20)
    num2 = random.randint(1,20)
    operator = random.choice(['+','-','*'])
    correct_answer(num1,num2, operator)

def hard_level():
    num1 = random.randint(1,50)
    num2 = random.randint(1,50)
    operator = random.choice(['+','-','*','/'])
    correct_answer(num1,num2, operator)

def main():
    difficulty_level = int(input("Choose Difficulty level\n1 for easy.\n2 for midium.\n3 for Hard.\n"))
    if difficulty_level == 1:
        easy_level()
    elif difficulty_level == 2:
        midium_level()
    elif difficulty_level == 3:
        hard_level()

main()







