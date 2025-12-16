def save_note(note_text):
    with open('notes.txt', 'a') as file:
        file.write(note_text +'\n')

print('Welcome to the Simple Note APP')
note = input('Type your note here: ')

save_note(note)
print('Your note has saved to notes.txt')

