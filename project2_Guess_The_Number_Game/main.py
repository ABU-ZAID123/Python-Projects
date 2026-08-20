import random
n = random.randint(1,50)


a = -1
guesses = 1
while(a !=n):
    a = int(input("Gues the number between 1-50: "))
    if(a>n):
        print("Lower number please.")
    elif(a<n):
        print("Higher number please.")
        guesses +=1

print(f'You guessed the number {n} correctly in {guesses} attempt') 
print("Congrates!")