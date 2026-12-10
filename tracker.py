import csv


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
        operation = input("What operation would you like to perform? ")
        if(operation == 'Add'):
            llist = get_id("Expense.csv")
            newid = int(llist[0]["ID"])
            line = llist[0]["Lines"]
            if(line == 0):
                id = id + newid
            else : 
                id = id + newid + 1
            description = input("Whats The occasion? ")
            amount = input("Whats The amount? ")
            date = input("whats the date (Format : DD/MM/YYYY)? ")
            expense = {"ID" : id, "Description" : description, "Amount" : amount, "Date" : date}
            with open("Expense.csv", mode='a', newline="",  encoding="utf-8") as file :
                writer = csv.DictWriter(file,fieldnames=lists)
                if(line == 0):
                    writer.writeheader()
                writer.writerow(expense)
        elif(operation == 'Quit'):
            break

main()


    
