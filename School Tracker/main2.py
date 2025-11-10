# school/main.py
from school import register, assign, report

def menu():
    while True:
        print("\n1. Register Student\n2. Register Teacher\n3. Add Subject\n4. Assign Teacher\n5. Show Report\n6. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Student name: ")
            grade = input("Grade: ")
            register.register_student(name, grade)
        elif choice == "2":
            name = input("Teacher name: ")
            subject = input("Subject: ")
            register.register_teacher(name, subject)
        elif choice == "3":
            sub = input("Subject name: ")
            register.register_subject(sub)
        elif choice == "4":
            teacher = input("Teacher name: ")
            subject = input("Subject name: ")
            assign.assign_teacher_to_subject(teacher, subject)
        elif choice == "5":
            report.show_report()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    menu()
