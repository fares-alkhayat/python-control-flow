print(5 == 5 and 3 > 7)

print(not 3 == 3)

# if statement

current_language = input('What programming language are you studying?').lower()

if current_language == 'python':
    print('You are studying Unit 4.')

elif current_language == 'javascript':
    print('You are studying units 1, 2 and 3.')

else: print('You are studying in the wrong class.')

# exercise

color = input('Enter "green", "yellow", "red": ').lower()
print(f'The user entered {color}')

if color == 'green':
    print('Go!')

elif color == 'yellow':
    print('Slow!')

elif color == 'red':
    print('Stop!')

else: print('Bogus!')