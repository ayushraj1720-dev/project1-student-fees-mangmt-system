import pickle

# ===== Pre-stored student records =====
students = [
    {"Roll": 1, "Name": "Ravi", "Class": "12A", "Stream": "Science", "Fees": 2500, "Month": "April"},
    {"Roll": 2, "Name": "Sneha", "Class": "12A", "Stream": "Commerce", "Fees": 2300, "Month": "April"},
    {"Roll": 3, "Name": "Amit", "Class": "12B", "Stream": "Arts", "Fees": 2200, "Month": "April"}
]

# Save default records to file
with open("fees.dat", "wb") as f:
    pickle.dump(students, f)

# ===== Functions =====
def display_all():
    with open("fees.dat", "rb") as f:
        data = pickle.load(f)
        print("\n---------- All Student Fee Records ----------")
        for s in data:
            print(f"Roll No   : {s['Roll']}")
            print(f"Name      : {s['Name']}")
            print(f"Class     : {s['Class']}")
            print(f"Stream    : {s['Stream']}")
            print(f"Fees Paid : {s['Fees']}")
            print(f"Month     : {s['Month']}")
            print("---------------------------------------------")

def insert_records():
    with open("fees.dat", "rb") as f:
        data = pickle.load(f)
    n = int(input("Enter number of records to add: "))
    for i in range(n):
        print(f"\nEnter details for student {i+1}:")
        roll = int(input("Enter Roll No: "))
        name = input("Enter Name: ")
        clas = input("Enter Class: ")
        stream = input("Enter Stream: ")
        fees = float(input("Enter Fees Amount: "))
        month = input("Enter Fees Month: ")
        data.append({"Roll": roll, "Name": name, "Class": clas, "Stream": stream, "Fees": fees, "Month": month})
    with open("fees.dat", "wb") as f:
        pickle.dump(data, f)
    print("\nRecords added successfully!")

def search_record():
    with open("fees.dat", "rb") as f:
        data = pickle.load(f)
    r = int(input("Enter Roll No to search: "))
    found = False
    for s in data:
        if s["Roll"] == r:
            print("\n---------- Record Found ----------")
            print(f"Roll No   : {s['Roll']}")
            print(f"Name      : {s['Name']}")
            print(f"Class     : {s['Class']}")
            print(f"Stream    : {s['Stream']}")
            print(f"Fees Paid : {s['Fees']}")
            print(f"Month     : {s['Month']}")
            print("----------------------------------")
            found = True
    if not found:
        print("\nRecord not found.")

def update_record():
    with open("fees.dat", "rb") as f:
      data = pickle.load(f)
    r = int(input("Enter Roll No to update: "))
    found = False
    for s in data:
        if s["Roll"] == r:
            print("\nOld Record:")
            print(f"Roll No   : {s['Roll']}")
            print(f"Name      : {s['Name']}")
            print(f"Class     : {s['Class']}")
            print(f"Stream    : {s['Stream']}")
            print(f"Fees Paid : {s['Fees']}")
            print(f"Month     : {s['Month']}")
            print("----------------------------------")
            s["Name"] = input("Enter new Name: ")
            s["Class"] = input("Enter new Class: ")
            s["Stream"] = input("Enter new Stream: ")
            s["Fees"] = float(input("Enter new Fees Amount: "))
            s["Month"] = input("Enter new Fees Month: ")
            found = True
            break
    if found:
        with open("fees.dat", "wb") as f:
            pickle.dump(data, f)
        print("\nRecord updated successfully!")
    else:
        print("\nRecord not found.")

def delete_record():
    with open("fees.dat", "rb") as f:
        data = pickle.load(f)
    r = int(input("Enter Roll No to delete: "))
    new_data = [s for s in data if s["Roll"] != r]
    if len(new_data) != len(data):
        with open("fees.dat", "wb") as f:
            pickle.dump(new_data, f)
        print("\nRecord deleted successfully!")
    else:
        print("\nRecord not found.")

# ===== Main Menu =====
print ("=======ABC PUBLIC SCHOOL, JAMSHEDPUR=====")
while True:
    print("\n--- Student Fees Management System ---")
    print("1. Display all records")
    print("2. Insert new records")
    print("3. Search record")
    print("4. Update record")
    print("5. Delete record")
    print("6. Exit")
    ch = int(input("Enter your choice: "))
    
    if ch == 1:
        display_all()
    elif ch == 2:
        insert_records()
    elif ch == 3:
        search_record()
    elif ch == 4:
        update_record()
    elif ch == 5:
        delete_record()
    elif ch == 6:
        print("Exiting program...")
        break
    else:
        print("Invalid choice! Try again.")


