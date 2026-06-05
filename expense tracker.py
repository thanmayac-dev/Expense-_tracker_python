import csv
from datetime import datetime
expense=[]
try:
    with open("expense.csv","r") as file:
        reader=csv.reader(file)
        for row in reader:
            if not row:
                continue;
            expense.append({"Description":row[0],"Amount":float(row[1]),"Month":row[2]})
except FileNotFoundError:
    with open("expense.csv","w") as file:
        pass
while True:
    print("1. Add expense\n2. View expense\n3. View total\n4.Exit\n")
    choice=input("choose: ")
    if choice=="4":
        print("\nExited...\n")
        break
    elif choice=="1":
        des=input("\nEnter description: ")
        amount=float(input("Enter amount: "))
        month=datetime.now().strftime("%B")
        expense.append({"Description":des,"Amount":amount,"Month":month})
        with open("expense.csv","a") as file:
            writer=csv.writer(file)
            writer.writerow([des,amount,month])
        print("Saved!\n")
        
    elif choice=="2":
        current_month=datetime.now().strftime("%B")
        print(f"-------{current_month}-------")
        for i in expense:
            print(f"{i['Description']}-{i['Amount']}\n")
    elif choice=="3":
        current_month=datetime.now().strftime("%B")
        total=0
        for i in expense:
            if(i["Month"]==current_month):
                total+=i['Amount']
        print(f"\nTotal spent in {current_month}: {total}\n")
        