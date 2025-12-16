questions = ('How many states do Nigeria have?',
            'How many days do we have in a week?', 
            "What is the captal of Lagos?", 
            'Can lion fly?', 
            'How many days make a week')

options = (('A. 72', 'B. 68', 'C 70', 'D. 36'),
            ('A. 7', 'B. 8', 'C 10', 'D. 6'),
            ('A. Oyo', 'B. Lagos', 'C Ikeja', 'D. Osogbo'),
            ('A. Yes', 'B. No', 'C I have no idea', 'D. Maybe'),
            ('A. 7', 'B. 8', 'C 10' , 'D. 6'))

answers = ('D', 'A', 'C', 'B', 'A')
guesses= [] 
score = 0 
quetion_num = 0


for question in questions:
    print('................................')
    print(question)
    for option in options[quetion_num]:
        print(option)
    
    guess = input('Enter (A, B, C, D): ').upper()
    guesses.append(guess)

    if guess == answers[quetion_num]:
        score  +=  1
        print('CORRECT')
    else:
        print('INCORRECT')
        print(f'{answers[quetion_num]} is the correct answer')
    
    quetion_num += 1