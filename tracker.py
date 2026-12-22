import csv
import os
from datetime import datetime
from datetime import date

def get_operation():
    while True: 
        operation = input("What is the opeartion you would like to perform? ")
        if(operation == "Add" or operation == "Del" or operation == "Total" or operation == "Quit"):
            return operation
        else :
            print("Invalid Operation")
    return 0

def get_description():
    while True:
        try:
            description = str(input("What's the Ocassion? "))
            break
        except ValueError:
            print("Description should be in string only")
    return description


def get_amount():
    while True:
        try:
            amount = int(input("What's the amount? "))
            if(amount < 0):
                print("Given amount can't be less than zero.")
            else :
                break
        except ValueError:
           print("Please give a Positive Number")
    return amount


def get_date():
    while True:
        try:
            day = int(input("What was the day? "))
            if(day > 0 and day <= 31):
                break
            else :
                print("Day should be in between from 1 to 31")
        except ValueError:
            print("Enter a Number")

    while True:
        try:
            month = int(input("What was the month? "))
            if(month > 0 and month <= 12):
                break
            else :
                print("Month should be in between from 1 to 12")
        except ValueError:
            print("Enter a Number")

    while True:
        try:
            year = int(input("What was the Year? "))
            if(year > 20 and year <= 26):
                break
            else :
                print("Enter a valid Year.")
        except ValueError:
            print("Enter a Number")

    date1 = f"{day}/{month}/{year}"
    listdate = datetime.strptime(date1, "%d/%m/%y").date()
    return listdate


def get_lines(name):
    lines = 0
    with open(name) as file:
        reader = csv.DictReader(file)
        for row in reader:
            lines = lines + 1
    return lines


def get_lastid(name):
    lists = []
    id = 0
    counter = 0
    with open(name) as file:
        reader = csv.DictReader(file)
        for row in reader:
            id = int(row["ID"])
            counter = counter + 1
    if counter == 0 :
        return 0
    else :
        return id



def check_empty(name):
    if os.path.getsize(name) == 0 :
        return True
    else :
        return False

def Add_Expense(lists):
    id = 0
    check = check_empty("Expense.csv")
    if(check == True):
        id = 0
    else :
        id = get_lastid("Expense.csv") + 1
    description = get_description()
    amount = get_amount()
    date = get_date()
    expense = {"ID" : int(id), "Description" : description, "Amount" : amount, "Date" : date}
    with open("Expense.csv", mode='a', newline="",  encoding="utf-8") as file :
        writer = csv.DictWriter(file,fieldnames=lists)
        if(check_empty("Expense.csv") == True):
            writer.writeheader()
        writer.writerow(expense)

    return expense

def Delete_Expense(header):
    check = check_empty("Expense.csv")
    if(check == True):
        print("File is aldready Empty, No expense To delete.")
        return None
    elif get_lines("Expense.csv") == 0 :
        print("Expense list is empty. Please add an expense and then try again. ")
        return None
    lists = []
    lastid = get_lastid("Expense.csv")
    with open("Expense.csv") as file :
        reader = csv.DictReader(file)
        for row in reader:
            lists.append(row)
    
    try:
        id = int(input("Please state the id of the expense you want to delete."))
    except ValueError:
        print("Enter a valid Id.")
        return None
    if(id > lastid or id < 0):
        print("Entered Id is not correct, please check once and try again. ")
        return None
    for row in reversed(lists):
        if(int(row["ID"]) == id ):
            lists.remove(row)
            break
        else:
            row["ID"] = int(row["ID"]) - 1
    with open("Expense.csv" , mode='w', newline= "", encoding="utf-8") as file:
        writer = csv.DictWriter(file,fieldnames=header)
        writer.writeheader()
        for row in lists:
            writer.writerow(row)

def Total_Expense(name):
    sum = 0
    with open(name) as file:
        reader = csv.DictReader(file)
        for row in reader : 
            sum = sum + int(row["Amount"])
    print(f"Your all expenses sum upto {sum} ")

def main():
    header = ["ID", "Description", "Amount", "Date"]
    id = 0
    while True :
        operation = get_operation()
        if(operation == 'Add'):
            Add_Expense(header)
        elif (operation == "Del"):
            Delete_Expense(header)
        elif (operation == "Total"):
            Total_Expense("Expense.csv")
        elif(operation == 'Quit'):
            break
    
main()
    
