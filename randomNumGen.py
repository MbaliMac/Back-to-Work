import random #load the random module to be used 
num = random.randint(1,100) 
#randomly generate an integer between 1 and 100
counter = 0 #integer variable will be used to count guesses

while True: #begin while loop statement with boolean value
  numGuess = int(input("Please enter a guess for a whole number between 1 to 100: "))
#aqcuire guess from user and store in integer type variable
  counter = counter = counter + 1
#after each guess in the while loop the counter increases by one
  
  if numGuess < num: 
#if statement checks if the numGuess is less than num using comparison operator
    print("Your guess is too low")

  elif numGuess > num:
#else if statement checks if numGuess is greater than
    print("Your guess is too high")
  else:
    print ("That was the correct number")
    print("Number correctly guessed in", counter, "tries!")
    break #breaks the while loop