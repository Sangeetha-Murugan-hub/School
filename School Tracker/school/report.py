# school/report.py
from school.register import students, teachers, subjects

def show_report():
    print("\n--- School Report ---")
    print(f"Students: {students}")
    print(f"Teachers: {teachers}")
    print(f"Subjects: {subjects}")
