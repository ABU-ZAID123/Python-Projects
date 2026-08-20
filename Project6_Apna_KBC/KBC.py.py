# Here we made a 'KBC' Game in which question will display to the user and he will give answer to 4 choices. And in last a particular amount will display which user get.

start = input('Press \"s\" for prashn aapke Screen ke upar:  ')

list_Questions = [ "(1)  What is Zaid's Favourite Habit???\n (a)  Playing Cricket,  (b)  Explore New places,  (c) Nah, He is foodie He wants to eat Mangoes."," (2) What is the Programming Language he Likes to work with???\n (a)  C++,  (b) Python,  (c)  Pyaar ki Bhasha."," (3) What he wants to be in Future???\n (a) A Good Person in every aspect of life,  (b)  Cricketer,  (c)  Thief that only stole hearts" ]
correct_result = ('c')
for ques in list_Questions:
    print(ques)
    correct_answer = input('Kya Lock kiya jaye: \n ')
    if (correct_answer == correct_result):
        print('7 crore')
    elif (correct_answer != correct_result):
        print('ye jawab galat hai aur aap bahar hote hai')





