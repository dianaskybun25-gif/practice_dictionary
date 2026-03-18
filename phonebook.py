phonebook = []

while True:
    command = input("Введіть команду (search/delete/add/show/exit): ")
    if command == "exite":
        break
    elif command == "add":
        name = input("Введіть ім'я: ")
        phone = input("Введіть номер телефону: ")
        phonebook.append({"name":name, "phone":phone})