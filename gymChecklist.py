gymChecklist = ["Water Bottle", "Earphones", "2 Bananas", "Towel", "Fitness Watch"] #creates a list structure of string variables
print("When I go to the gym I have to remember: ")
print(gymChecklist)

print(len(gymChecklist)) #uses the len function to count the number of items in the structure
gymChecklist.sort() #uses the sort function to order the list alphabetically 
print(gymChecklist) #displays the newly ordered list
gymChecklist.sort(reverse = True) #will reverse the sorting order

gymChecklist.append(input("What should I add to my gym checklist? ")) #asks user for a suggestion which is then added to the list
print(gymChecklist)
