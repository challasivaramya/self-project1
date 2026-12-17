import json
from prettytable import PrettyTable
default_file="records.json"
data=default_file
summary="total.json"
def enter_entry():
    input_str=input("Enter the entry! \n")
    strs=input_str.split(maxsplit=3)
    length=len(strs)
    Type=None
    category=None
    amount=None
    amt=None
    note=""
    if(length<1):
        print("No entry is given")
        return 0
    if(length==1):
        print("Only type provided\n")
        return 0
    else:
        Type=strs[0].strip().upper()
    if(length ==2):
        print("Only type and category provided\n")
        return 0
    else:
        category=strs[1].strip().lower()
    amount=strs[2].strip()
    try:
        amt=float(amount)
        if amt<=0:
            print("Amount cant be negative or zero\n")
            return 0
    except ValueError:
        print("Third argument is the value needs to be numeric!!!\n")
        return 0
    if(length==4):
        note=strs[3].strip()
    py_obj={"Type":Type , "category":category,"amount":amt,"note":note}
    try:
        with open(data,"r") as file:
            try:
                file_text=json.load(file)
            except json.JSONDecodeError:
                file_text=[]
    except FileNotFoundError:
        file_text=[]   
    file_text.append(py_obj)
    with open(data,"w") as file:
        json.dump(file_text,file,indent=4)

    totals={}
    try:
        with open(summary,"r") as file:
            try:
                totals=json.load(file)
            except json.JSONDecodeError:
                totals={}
    except FileNotFoundError:
        totals={}
    

    if Type not in totals:
        totals[Type]={}
        totals[Type]["total"]=0
    if category in totals[Type]:
        totals[Type][category]+=amt
    else:
        totals[Type][category]=amt
    totals[Type]["total"]+=amt

        
    with open(summary,"w") as file: 
        json.dump(totals,file,indent=4)

   


    return 1

def get_summary():
    try:
        with open(summary,"r") as file:
            try:
                text=json.load(file)
                for Type,cats in text.items():
                    table=PrettyTable()
                    table.title="Type --- "+Type
                    table.field_names=["Category","Amount"]
                    for cat,val in cats.items():
                        table.add_row([cat,val])
                    print(table)
            except json.JSONDecodeError:
                print("An empty summary file possibly")
    except FileNotFoundError:
        print(summary , " file doesn't exist")

def get_entries():
    try:
        with open(data,"r") as file:
            try:
                text=json.load(file)
                table=PrettyTable()
                l=len(text)
                for i in range(l):
                    cols=["S.No","Type","category","amount","note"]
                    table.field_names=cols
                    row=[i+1,*[text[i][col] for col in cols[1:]]]
                    table.add_row(row)
                print(table)
            except json.JSONDecodeError:
                print("An empty file possibly")
    except FileNotFoundError:
        print(data, " file doesnt exist")

def remove_entry():
    get_entries()
    inp=input("Enter the number for the entry to be removed!")
    index=None
    try:
        index=int(inp)
        if index<=0:
            print("Index can't be negative or zero\n")
            return 0
    except ValueError:
        print("Index needs to be integer!!!\n")
        return 0
    records=[]
    try:
        with open(data,"r") as file:
            try:
                records=json.load(file)
                if(index>len(records)):
                    print("Index outof bounds\n")
                    return 0
                removed=records[index-1]
                del records[index-1]
            except json.JSONDecodeError:
                print("File is empty\n")
                return 0
    except FileNotFoundError:
        print (data, " file not found \n")
        return 0

    totals={}
    try:
        with open(summary,"r") as file:
            try:
                totals=json.load(file)
                if(removed["Type"] not in totals):
                    print("Error!!!\n",removed["Type"],"is not in ",summary," file\n")
                    return 0
                if("total" not in totals[removed["Type"]]):
                    print("Total field not in ",removed["Type"],"\n")
                    return 0
                if(removed["category"] not in totals[removed["Type"]]):
                    print(removed["category"], " field not in ",removed["Type"],"\n")
                    return 0
                totals[removed["Type"]]["total"]-=removed["amount"]
                totals[removed["Type"]][removed["category"]]-=removed["amount"]
                if abs(totals[removed["Type"]][removed["category"]])<1e-9:
                    del totals[removed["Type"]][removed["category"]]
                if(len(totals[removed["Type"]])<=1 or abs(totals[removed["Type"]]["total"])<1e-9):
                    del totals[removed["Type"]]
            except json.JSONDecodeError:
                print(summary ," file is empty!!!\n")
                return 0
    except FileNotFoundError:
        print(summary, "file not found \n")
        return 0
            
    with open(data,"w") as file:
        json.dump(records,file,indent=4)
    with open(summary,"w") as file:
        json.dump(totals,file,indent=4)


def filter_entry():
    inp=input("Enter the type for filtering...")
    filter_type=inp.strip().upper()
    rceords={}
    try:
        with open(data,"r") as file:
            try:
                records=json.load(file)
                inp=input("Do ypu want to filter further by category? \n Enter y for YES else something else ")
                if(inp=="y"):
                    cat=input("Enter the category")
                    category=cat.strip().lower()
                    filtered_list=[record  for record in records if record["Type"]==filter_type and record["category"]==category ]
                    if not filtered_list:
                        print("NONE... Empty")
                        return 0
                    table=PrettyTable()
                    table.title="Type: "+filter_type + " and Category: "+category.upper()
                    l=len(filtered_list)
                    for i in range(l):
                        cols=["S.No","amount","note"]
                        table.field_names=cols
                        row=[i+1,*[filtered_list[i][col] for col in cols[1:]]]
                        table.add_row(row)
                    print(table) 
                else :
                    filtered_list=[record  for record in records if record["Type"]==filter_type ]
                    if not filtered_list:
                        print("NONE... Empty")
                        return 0
                    table=PrettyTable()
                    table.title="Type: "+filter_type 
                    l=len(filtered_list)
                    for i in range(l):
                        cols=["S.No","category","amount","note"]
                        table.field_names=cols
                        row=[i+1,*[filtered_list[i][col] for col in cols[1:]]]
                        table.add_row(row)
                    print(table) 
            except json.JSONDecodeError:
                print("Empty ",data," file\n")
                return 0
    except FileNotFoundError:
        print("No",data," file found\n")

print("What action do you want to do? \n 1) Enter an entry \n 2) View Entries \n 3) Check Summary \n 4)Remove entry \n 5)Filter_entry")
print("="*50)
print("Click 'q' for quitting interactive mode")
print("="*50,"\n")
while True:
    op=input().strip()
    if(op=="q"):
        print("Quitting...\n")
        break
    elif op=="1":
        enter_entry()
    elif op=="2":
        get_entries()
    elif op=="3":
        get_summary()
    elif op=="4":
        remove_entry()
    elif op=="5":
        filter_entry()
    else:
        print("Invalid operation\n")
    

