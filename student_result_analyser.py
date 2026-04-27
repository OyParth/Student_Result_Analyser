print("------------Enter Student Details-------------")
students = []

while True:
    rcard = {}

    rcard["name"] = input("Enter Name: ")
    rcard["roll"] = int(input("Enter Roll No: "))

    print("Enter Result:-")
    rcard["Physics"] = float(input("Enter marks of Physics: "))
    rcard["Chemistry"] = float(input("Enter marks of Chemistry: "))
    rcard["Math"] = float(input("Enter marks of Math: "))
    rcard["English"] = float(input("Enter marks of English: "))
    rcard["IP"] = float(input("Enter marks of IP: "))

    total = (rcard["Physics"] + rcard["Chemistry"] +
             rcard["Math"] + rcard["English"] + rcard["IP"])
    rcard["Total"] = total
    rcard["Percentage"] = total / 5

    
    if rcard["Percentage"] >= 90:
        rcard["Grade"] = "A"
    elif rcard["Percentage"] >= 75:
        rcard["Grade"] = "B"
    elif rcard["Percentage"] >= 50:
        rcard["Grade"] = "C"
    elif rcard["Percentage"] >= 40:
        rcard["Grade"] = "D"
    else:
        rcard["Grade"] = "F"

    
    if rcard["Percentage"] >= 40:
        rcard["Result"] = "Pass"
    else:
        rcard["Result"] = "Fail"

    students.append(rcard)

    choice = input("Add another student? (y/n): ")
    if choice.lower() != 'y':
        break



while True:
    print("\n===== MENU =====")
    print("1. Show All Students")
    print("2. Search by Roll No")
    print("3. Exit")

    ch = input("Enter choice: ")

    if ch == '1':
        print("\n-------- All Student Records --------")
        for s in students:
            print("\n-----------------------------")
            print("Name       :", s["name"])
            print("Roll No    :", s["roll"])
            print("Physics    :", s["Physics"])
            print("Chemistry  :", s["Chemistry"])
            print("Math       :", s["Math"])
            print("English    :", s["English"])
            print("IP         :", s["IP"])
            print("Total      :", s["Total"])
            print("Percentage :", s["Percentage"])
            print("Grade      :", s["Grade"])
            print("Result     :", s["Result"])

    elif ch == '2':
        roll = int(input("Enter Roll No to search: "))
        for s in students:
            if s["roll"] == roll:
                print("\n-------- Student Found --------")
                print("Name       :", s["name"])
                print("Roll No    :", s["roll"])
                print("Physics    :", s["Physics"])
                print("Chemistry  :", s["Chemistry"])
                print("Math       :", s["Math"])
                print("English    :", s["English"])
                print("IP         :", s["IP"])
                print("Total      :", s["Total"])
                print("Percentage :", s["Percentage"])
                print("Grade      :", s["Grade"])
                print("Result     :", s["Result"])
                break
        else:
            print("Student not found!")

    elif ch == '3':
        print("Exiting...")
        break

    else:
        print("Invalid choice!")