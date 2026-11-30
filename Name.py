import sys	
	#imports the system function to utilise its functions and variables
print ('argument list', sys.argv) 
	#the arguement vector (argv) stores arguements passed as a list of string
	#print function which displays the list of arguments passed to the program
name = sys.argv[1]
	#creates the 'name' variable and stores the command line argument
	#index 0 is the program/file name and 1 is the first argument
print ("Hello {}. How are you?".format(name))
	#shows a sentence where the input name is substitued into the curly brackets