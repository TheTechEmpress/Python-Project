with open('notes.txt', 'w') as file:
    file.write('This is my first python file\n')
    file.write('Keep it up Abake\n')

with  open('notes.txt', 'r') as file:
    read = file.read()
    print('NYSC note:\n', read)
     
# append to file
with  open('notes.txt', 'a') as file:
    file.write("\nThis is a new note")
