import csv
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
            if(month > 0 and month <= 31):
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


def get_id(name):
    lists = []
    lines = 0
    id1 = 0
    with open(name) as file:
        reader = csv.DictReader(file)
        for row in reader:
            id1 = row["ID"]
            lines = lines + 1
    temp = {"ID" : id1, "Lines" : lines}
    lists.append(temp)
    return lists

def main():
    lists = ["ID", "Description", "Amount", "Date"]
    id = 0
    while True :
        operation = get_operation()
        if(operation == 'Add'):
            llist = get_id("Expense.csv")
            newid = int(llist[0]["ID"])
            line = llist[0]["Lines"]
            if(line == 0):
                id = id + newid
            else : 
                id = id + newid + 1
            description = get_description()
            amount = get_amount()
            date = get_date()
            expense = {"ID" : id, "Description" : description, "Amount" : amount, "Date" : date}
            with open("Expense.csv", mode='a', newline="",  encoding="utf-8") as file :
                writer = csv.DictWriter(file,fieldnames=lists)
                if(line == 0):
                    writer.writeheader()
                writer.writerow(expense)
        elif(operation == 'Quit'):
            break
main()


    
