height = float(input("Please enter your height in meters: ")) #takes a float input from the user and stores it in the variable height
weight = float(input("And your weight in kilograms: "))
personalBMI = "" #empty string variable assigned to be used later

calculatedBMI = weight / (height ** 2) #performs arithmatic consisting of division and powers
print("As you weight ", weight,
     "at a height of ", height,
     "you have a BMI of ", calculatedBMI)

if calculatedBMI <= 18.4: #creates if statement to check condition of equal to less than
    personalBMI = "underweight" #assigns personalBMI variable with a category
elif (calculatedBMI >= 18.5 and calculatedBMI <= 24.9): #logical operator combines two conditions
    personalBMI = "preferred physique"
elif (calculatedBMI >= 25 and calculatedBMI <= 29.9):
    personalBMI = "overweight"
elif calculatedBMI >= 30:
    personalBMI = "clinically obese"
else:
    personalBMI = "invalid proportions" #if no previous condition met this is the result

print ("As a result of your calculated BMI", calculatedBMI,
      "you are categorised as ", personalBMI)

