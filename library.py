books = {}
while True:
    print("\n===== LIBRARY SYSTEM =====")
    print("1. Add Book")
    print("2. Issue Book")
    print("3. Return Book")
    print("4. View Books")
    print("5. Exit")
    choice = input("Enter choice: ")
    if choice == "1":
        name = input("Enter book name: ")
        qty = int(input("Enter quantity: "))
        if name in books:
            books[name] += qty
        else:
            books[name] = qty
        print("Book added!")
    elif choice == "2":
        name = input("Enter book name: ")
        if name in books and books[name] > 0:
            books[name] -= 1
            print("Book issued!")
        else:
            print("Not available")
    elif choice == "3":
        name = input("Enter book name: ")
        if name in books:
            books[name] += 1
        else:
            books[name] = 1
        print("Book returned!")
    elif choice == "4":
        print("\nBooks List:")
        for b, q in books.items():
            print(b, ":", q)
    elif choice == "5":
        break
