secret_word = "mercedes"
guess = ""
guess_count = 0
guess_limit = 3
out_of_guesses = False
while secret_word != guess and not(out_of_guesses):
    if guess_count < guess_limit :
     guess = input("Enter guess :")
     guess_count += 1
    else :
          out_of_guesses = True
if out_of_guesses:
    print("out of guesses, You Lose!")
else:
    print("You guessed it right, You Win!")    
secret_word = "BMW"
guess = ""
guess_count = 0
guess_limit = 3
out_of_guesses = False
while secret_word != guess and not(out_of_guesses):
   if guess_count < guess_limit:
    guess = input("Enter Guess :")
    guess_count += 1
   else: 
      out_of_guesses = True
if out_of_guesses:
   print("You Lose! wa wa")
else: 
   print("You Win my Nigga!")
   secret_word = "Ronaldo"
   guess = ""
   guess_count = 0
   guess_limit = 5
   out_of_guesses = False
   while secret_word != guess and not(out_of_guesses):
      if guess_count < guess_limit:
         guess = input("Enter a Name: ")
         guess_count += 1
      else:
         out_of_guesses = True
if out_of_guesses:
   print("wa wa!, You lose! ")
else:
   print("Booyah!, You Win! ")





word = "Ronaldo"
guess = ""
guess_count = 0 
guess_limit = 3
out_of_guesses = False
while word != guess and not(out_of_guesses):
   if guess_count < guess_limit:
      guess = input("Who is the Goat of football? :")
      guess_count += 1
   else:
      out_of_guesses = True
if out_of_guesses:
   print("shame on you for not knowing the goat! ")
else:
   print("You are Goddamn Right!")
