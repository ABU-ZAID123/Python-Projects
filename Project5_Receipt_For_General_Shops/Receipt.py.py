# Making a calculator for a kirana store which calculates items price until press q and prints total of the price and make a Receipt Generator that generate bill in which included item, price, total
from rich import print
sum = 0
print('[green]\t\t\t\tZaid Kirana Store>>>[/green]')
while(True):    
    user_input = input('Enter the Item Price:  ')
    if (user_input != 'q'):
        sum += int(user_input)
    else:
        print(f'\n\tTotal Price is {sum}')
        break