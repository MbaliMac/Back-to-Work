import time #load the time module to be used 

def anniversaryCalculator():
#define command lets us create a section of code that can be used as a function
  annDate = input("On what day did you get married ? (dd/mm/yyyy)")
#asks user for wedding date specifying format
  annDate = time.strptime(annDate, "%d/%m/%Y")
#time function which reads the inputed date into a structured time value
  currentDate = time.strftime("%d/%m/%Y", time.localtime())
#time fucnction that takes the local time insto a strcuted time value into a variable
  daysRemaining = (time.mktime(annDate) - time.mktime(currentDate)) / 86400
#calculate days until next anniversary
print("You have", int(daysRemaining), "until your next anniversary!")

#Main Section
anniversaryCalculator()
#will execute the user-defined function when program is run
