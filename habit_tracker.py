habits = ["Exercise", "Read", "Code", "Drink Water"] # array of items
completed_list = [] # empty array which is used to store the items you completed

while True: 

    print("Your habits for today:") 

    for i in range(len(habits)): # gives you range(4) which produces 0,1,2,3
        print(f"{i + 1}. {habits[i]}") # f = Sequence of characters enclosed in quotation marks {i + 1} since it starts at 0, 1., 2., 3., 4.

    completed = input("Which habit did you complete (enter a number): ") # whatever number you choose is stored inside of here
    completed_list.append(completed) # you add the number you inputted into the empty array
    
    addmore = input("Another one? (y/n): ") # Checks if you want to continue adding more habits completed
    if addmore == "n": # condition to check if user inputted n, if so, stop the loop
        break

print(f"These are the tasks you've done: {completed_list}") # print out the completed list