# import libraries
import random

# generate a random integer between 1 and 100
number = random.randint(1, 100)

# set the number of guesses
guesses = 5

print('I have a random number from 1 to 100')
print('You have 5 guesses to find it')

# repeats for 5 numbers
for i in range(guesses):
    guess = int(input('enter your guess '))
    if guess == number:
        # if they guessed correct tell them they got the number
        print('you guessed the number!')
        break
    elif guess > number:
        # feedback on too high
        print('too high!')
    else:
        #feedback on too low
        print('too low!')
    # tell them how many guesses left
    print('Guesses remaining:', guesses - i - 1)
# if they didnt guess right tell them what it was
else:
    print('You ran out of guesses.')
    print('the number was: ', number)

        
    
