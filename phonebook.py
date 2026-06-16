numlist= []

def add():
     
    name = input("Enter Name: ")
    number = input("Enter Number: ")
    contact = {
        "name": name,
        "number": number
    }
    numlist.append(contact)
    print("contact Added!")

def update():

    name = input("Enter name to update: ")
    for contact in numlist:
        if contact["name"] == name:
            contact["number"] = input("Enter new number: ")
            print("contact updated!")
            return
        print("contact not found!")

def update():

    name = input("Enter name to update:")
    for contact in numlist:
        if contact["name"] == name:
           contact["numbar"] = input("Enter new number:")
           print("contact updated!")
           return
    print("contact not found!")

def delete():
    name = input("Enter name to delete: ")
    for contact in numlist:
        contact["name"] == name
        numlist.remove(contact)
        print("contact deleted!")
        return
    print("contact not found:")

def view():
    if len(numlist) == 0:
        print("no contact found")
    else:
        for contact in numlist:
            print(contact)

def menu():

    print("""
1. add
2. update
3. delete
4. viwe
5. exit
    """)
def askuser():
    choice = input("enter choice:")
    return choice

while True:
    menu()

    match choice:
        case '1':
            add()

        case '2':
            update()

        case '3':
            delete()

        case '4':
           view()

        case '5':
            print("program closed")
            break

        case _:
            print("Invalid choice")    

