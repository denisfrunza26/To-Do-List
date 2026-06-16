# To do list.
ToDoList=[]
print("Welcome to the to do list.")
while True:
    print("(1) See your to do list.")
    print("(2) Add a task to your to do list.")
    print("(3) Delete a task from your to do list.")
    print("(4) See the next thing to do (the first on the list).")
    print("(5) Your to do list settings.")
    print("(6) Exit.")
    user_choice=input("Make your choice> ")
    if user_choice=="1" and ToDoList==[]:
        print("Your to do list is empty.")
    elif user_choice=="1" and ToDoList!=[]:
        number = 1
        for task in ToDoList:
            print(number, "-", task)
            number+=1
    elif user_choice=="2":
        Added_task=input("Add your task> ")
        if Added_task!="" and ToDoList==[]:
            ToDoList.append(Added_task)
            print("Task is added.")
        elif Added_task!="" and ToDoList!=[]:
            print("Where do you want to put your task (number)?")
            ins_num=int(input("Put the number> "))
            ToDoList.insert(ins_num, Added_task)
            print("Task is added.")
        else:
            print("The task cannot be empty.")
    elif user_choice=="3" and ToDoList!=[]:
        Choosed_number=int(input("Put the number of the task you want to delete> "))
        if Choosed_number >= 1 and Choosed_number <= len(ToDoList):
            ToDoList.pop(Choosed_number-1)
            print("Task is deleted.")
        else:
            print("There is no such task.")
    elif user_choice=="3" and ToDoList==[]:
        print("Your to do list is empty.")
    elif user_choice=="4" and ToDoList==[]:
        print("Your to do list is empty.")
    elif user_choice=="4" and ToDoList!=[]:
        print("The next thing to do is:", ToDoList[0])
    elif user_choice=="5" and ToDoList!=[]:
        print("What do you want to do with your to do list?")
        print("1. Sort your to do list.")
        print("2. Search the minimum range in your to do list.")
        print("3. Search the maximum range in your to do list.")
        print("4. See the lenght of your to do list.")
        set_choice=input("Choose the setting number> ")
        if set_choice=="1":
            ToDoList.sort()
            print("Your to do list was sorted.")
        elif set_choice=="2":
            print("The minimum range in your to do list is:")
            print(min(ToDoList))
        elif set_choice=="3":
            print("The maximum range in your to do list is:")
            print(max(ToDoList))
        elif set_choice=="4":
            print("The lenght of your to do list is:")
            print(len(ToDoList))
        else:
            print("Error")
    elif user_choice=="5" and ToDoList==[]:
        print("You cannot use settings on an empty list.")
    elif user_choice=="6":
        print("Goodbye.")
        break
    else:
        print("Error")