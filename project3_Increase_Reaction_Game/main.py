import random
from colorama import Fore

words = ["Blue","Red","White","Yellow","Green","Cyan","Magenta"]
colors = [Fore.CYAN, Fore.MAGENTA, Fore.RED, Fore.WHITE, Fore.YELLOW]







computer_word = random.choice(words)
computer_color = random.choice(colors) 
# print(Fore.BLUE,"Tell Color Not Word")
print(computer_word,computer_color)


