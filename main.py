# Student Management System using File Handling

def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    
    with open("students.txt", "a") as f:
        f.write(name + "," + roll + "\n")
    
    print("Student added successfully!\n")


def view_students():
    try:
        with open("students.txt", "r") as f:
            data = f.readlines()
            
            if not data:
                print("No records found.\n")
            else:
                print("\nStudent Records:")
                for line in data:
                    name, roll = line.strip().split(",")
                    print(f"Name: {name}, Roll No: {roll}")
                print()
    except FileNotFoundError:
        print("No file found.\n")


def main():
    while True:
        print("1. Add Student")
        print("2. View Students")
        print("3. Exit")
        
        choice = input("Enter choice: ")
        
        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            print("Exiting...")
            break
        else:
            print("Invalid choice!\n")


if __name__ == "__main__":
    main()
