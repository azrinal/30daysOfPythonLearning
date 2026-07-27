import random

selections = ['H', 'T']
computerChoice = random.choice(selections)
print("********** Welcome to the Guessing Game! ********")
print("_______________________________________________")
print("Make a guess Heads or Tails ?")
choice = input("Enter H for Heads or T for Tails: ")
choice = choice.upper()

if choice == computerChoice:
    print("Congratulations! You guessed it right :)")
    print("Computer Choice: ", computerChoice, "Your Choice: ", choice)
else:
    print("Sorry, better luck next time :(")
    print("Computer Choice: ", computerChoice, "Your Choice: ", choice)
