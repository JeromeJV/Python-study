
import random

guess = random.randint(1, 10)
number = 0

while number != guess:
  number = int(input("Guess the number: "))
  if number < guess:
    print("Your guess is too low")
  elif number > guess:
    print("Your guess is too high") 
else:
    print("You guessed the number!")
