import json
import time
from datetime import datetime
from pathlib import Path

def convert_timestamp(val): ##Convert string iso format to datetime
    return datetime.fromisoformat(val) 

def start_menu():
    file_path = Path("storage.json") ## name the path

    if not file_path.exists():
        file_path.write_text("{}") ## Write path incase JSON file not there

    with open("storage.json", "r") as f: ##Opens json file normally.
        data = json.load(f)

    for key, value in data.items():
        if isinstance(value[0], str): ##Convert string iso formats to datetime for easier implementationm
            value[0] = convert_timestamp(value[0])

        time_remaining = value[0] - datetime.now() ##Calculates how many days left till due date

        if value[1] == "high":
            if time_remaining.days == 0: ##Custom messages for HIGH priority
                print(f"\n{key.upper()} is due TODAY!")
                time.sleep(1.5)
                for x in range(5): print("DO IT NOW!!!!")
                time.sleep(3)
            elif time_remaining.days < 0:
                print(f"\n{key.upper()} has not been handed in and is LATE!")
                time.sleep(1.5)
                for x in range(3): print("LATE!!!!")
                time.sleep(3)
            elif time_remaining.days <= 7:
                print(f"\n{key.upper()} is due in {time_remaining.days} DAYS!")
                time.sleep(1.5)
                print("DO ITTT!!!!!")
                time.sleep(3)
        elif value[1] == "mid": ##Custom messages for mid priority
            if time_remaining.days == 0:
                print(f"\n{key.upper()} is due TODAY!")
                time.sleep(3)
            elif time_remaining.days < 0:
                print(f"\n{key.upper()} has not been handed in and is LATE!")
                time.sleep(1.5)
                print("LATE!!!!")
                time.sleep(3)
            elif time_remaining.days <= 3:
                print(f"\n{key.upper()} is due in {time_remaining.days} days.")
                time.sleep(3)
        elif value[1] == "low": ##Custom messages for low priority
            if time_remaining.days == 0:
                print(f"\n{key.upper()} is due TODAY!")
                time.sleep(3)
            elif time_remaining.days < 0:
                print(f"\n{key.upper()} has not been handed in and is LATE!")
                time.sleep(1.5)
                print("LATE!!!!")
                time.sleep(3)
            elif time_remaining.days <= 1:
                print(f"\n{key.upper()} is due in TOMMOROW.")
                time.sleep(3)


    while True:
        try:
            print("\n=== Task Menu ===")
            
            print("\nPlease Select from the following options: \n(1) Create a Task \n(2) Complete a Task \n(3) See all Tasks\n(4) Modify a Task \n(5) Quit & Save \n(6) Clear JSON")
            
            print("\nChoice: ", end=" ")
            
            choice = int(input())

            if choice == 1: ##Create a task
                print("Type in the Name of the task:", end=" ")
                task = input().lower()

                while task in list(data.keys()): ##Check for Repetitive task names
                    print("A task of this name already exists in the system, please type in an original NEW name. (Keep in mind capitalisation doesn't matter, please change letters.)")
                    print("Or if exit, please press 5")
                    print("Name:", end=" ")

                    task = input().lower()

                    if task == "5": ##Brute force exit option
                        return

                print("Due date (DD/MM): ", end=" ")
                due_date = input()

                while True:
                    try:
                        final_date = (due_date + "/" + datetime.now().strftime("%Y")).split("/") ##Gather day, month, year then store them into a list for formatting later
                        obj = datetime(int(final_date[2]), int(final_date[1]), int(final_date[0])) ##Format into a datetime obj

                        break
                    except:
                        print("\nInvalid Input! Please Try again.")
                        print("Or if exit, please press 5")
                        print("Date (DD/MM): ", end=" ")
                        due_date = input()

                        if due_date == "5": ##Brute force exit option
                            return

                print("Priority (High/Mid/Low): ", end=" ")
                priority = input().lower()

                while priority not in ["high", "mid", "low"]: ##Make sure priority format is right
                    print("\nInvalid Input! Try again: (High/Mid/Low)")
                    print("Priority: ", end=" ")
                    priority = input().lower()

                ##No brute force exit option here becuz user would've left earlier

                data[task] = [obj, priority] ##Update temporary dict/file

                with open("storage.json", "w") as f: ##Update JSON
                    json.dump(data, f, indent=4, default=str)

                time.sleep(1)

                print("\nTasked Assigned!")

                continue
            elif choice == 2: ##Complete Task
                if not data: ##If no tasks to do then notify user
                    print("\nNO TASKS ARE DUE!!!")
                    time.sleep(3)
                    continue

                print("\nPlease type in the name of the task you have completed: ", end=" ")  ##Get task completed
                task = input().lower()

                while True: ##Loop to try deleting task until user fixes problem
                    try:
                        del data[task]

                        with open("storage.json", "w") as f: ##Update JSON file and delete task
                            json.dump(data, f, indent=4, default=str)

                        time.sleep(1)

                        print("\nTask Removed!")

                        break
                    except:
                        print("\nInvalid name! \nTasks that are due:")
                        print(list(k.upper() for k in data.keys())) ##Lists out all tasks for user to fix their error

                        time.sleep(3)

                        print("Please type in the ACCURATE name of the task you have completed:")
                        print("Or if exit, please press 5.")
                        print("Accurate name: ", end = " ")
                        task = input().lower() ##Get accurate name of task and update

                        if task == "5": ##Brute-force exit option
                            return
            elif choice == 3: ##See All Tasks
                if not data: ##Notify user no tasks are due
                    print("\nNO TASKS ARE DUE!!!\n")
                    continue

                for key, value in data.items(): ##Prints out all details about database, each task on its own line
                    print(f"{key.upper()} is due: {value[0].strftime("%m-%d")}, Priority: {value[1].upper()}.\n")

                time.sleep(3)
            elif choice == 4: ##Modify Tasks
                print("\nPlease state the task you want to edit:", end=" ")
                task_name = input().lower() ##Get the task to edit

                while task_name not in list(data.keys()): ##Make sure the task is in the database
                    print("\nError! Task is not listed. Please refer to below.")
                    print(list(k.upper() for k in data.keys()))
                    time.sleep(3)
                    print("\nPlease re-enter name of task.")
                    print("Or if exit, please press 5")
                    print("Accurate name of task:", end=" ")
                    task_name = input().lower()

                    if task_name == "5": ##Brute-force exit option
                        return

                print("What do you want to edit? (Date/Priority)", end=" ")
                edit = input().lower() ##Get property user wants to edit

                while True: ##Make sure option provided is sufficient
                    if edit == "date":
                        print("\nPlease enter your new due date: (DD/MM)", end=" ")
                        new_date = input()

                        while True:
                            try:
                                final_date = (new_date + "/" + datetime.now().strftime("%Y")).split("/") ##Split day, month and year into elements in a list
                                obj = datetime(int(final_date[2]), int(final_date[1]), int(final_date[0])) ##Join into a datetime object
                        
                                break
                            except:
                                print("\nInvalid Input! Please Try again.") ##In the case that date month format wasn't typed properly
                                print("Or if exit, please press 5")
                                print("Accurate date (DD/MM):", end=" ")
                                new_date = input() ##Brute-force exit option

                                if new_date == "5":
                                    return

                        data[task_name][0] = obj ##Update temporary dict/file
                        with open("storage.json", "w") as f: ##Update JSON file
                            json.dump(data, f, indent=4, default=str)

                        print("\nTask updated!")
                        time.sleep(3)
                        break
                    if edit == "priority":
                        print("\nPlease enter task's new priority: (High/Mid/Low)", end=" ")
                        new_prior = input().lower()

                        while True: ##Check formatting of new priority
                            if new_prior in ["high", "mid", "low"]: 
                                data[task_name][1] = new_prior ##Update temporary dict/file

                                with open("storage.json", "w") as f: ##Update JSON file
                                    json.dump(data, f, indent=4, default=str)

                                break
                            else:
                                print("\nInvalid input! Please retype task's new priority.")  ##Notify user on improper formatting 
                                print("Or if exit, please press 5")
                                print("New Priority (High/Mid/Low):", end=" ")
                                new_prior = input().lower()

                                if new_prior == "5": ##Brute-force exit option
                                    return

                        print("\nTask updated!")
                        time.sleep(3)
                        break
                    else:
                        print("\nInvalid! No option provided! Please re-type.", end=" ") ##Inform user option provided was not sufficient
                        print("Or if exit, please press 5")
                        print("New option (Date/Priority):", end=" ")
                        edit = input().lower() ##Get new option
                        continue
            elif choice == 5: ##Exit and save
                print("\nExiting...")

                with open("storage.json", "w") as f: ##Update JSON file to newest
                    json.dump(data, f, indent=4, default=str)

                time.sleep(2)
                break
            elif choice == 6: ##Clear database
                data = {} ##Create an empty file

                with open("storage.json", "w") as f: ##Update JSON file to an empty one
                    json.dump(data, f, indent=4, default=str)

                print("\nCleared.")

                time.sleep(2)

                continue
        except ValueError: ##TO handle no sufficient option provided
            print("Invalid Input! Please Try again in a moment.")

            time.sleep(2)

    return


if __name__ == "__main__":
    start_menu()