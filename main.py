import json
default_file="records.json"
data=default_file
def enter_entry():
    input_str=input("Enter the entry! \n")
    strs=input_str.split(maxsplit=3)
    length=len(strs)
    Type=None
    category=None
    amount=None
    amt=None
    note=None
    if(length<1):
        print("No entry is given")
        return 0
    if(length==1):
        print("Only type provided\n")
        return 0
    else:
        Type=strs[0].strip()
    if(length ==2):
        print("Only type and category provided\n")
        return 0
    else:
        category=strs[1].strip()
    amount=strs[2].strip()
    try:
        amt=float(amount)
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
    return 1

def get_entries():
    try:
        with open(data,"r") as file:
            try:
                text=json.load(file)
                for entry in text:
                    print(entry,"\n")
            except json.JSONDecodeError:
                print("An empty file possibly")
    except FileNotFoundError:
        print("File doesnt exist")

op=input("What do you want to do?\n  1) Enter an entry \n 2) Get an entry \n")
if(op=="1"):
    if enter_entry():
        print("Successful")
    else:
        print("couldnt add the entry")
elif (op=="2"):
    get_entries()
else:
    print("Operation not defined")

