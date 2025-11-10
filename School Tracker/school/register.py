# school/register.py
students = []
teachers = []
subjects = []

def register_student(name, grade):
    students.append({"name": name, "grade": grade})
    print(f"Student registered: {name} - Grade {grade}")

def register_teacher(name, subject):
    teachers.append({"name": name, "subject": subject})
    print(f"Teacher registered: {name} - {subject}")

def register_subject(sub_name):
    subjects.append(sub_name)
    print(f"Subject added: {sub_name}")
