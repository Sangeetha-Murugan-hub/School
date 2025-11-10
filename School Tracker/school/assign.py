# school/assign.py
assignments = []

def assign_teacher_to_subject(teacher, subject):
    assignments.append({"teacher": teacher, "subject": subject})
    print(f"Assigned {teacher} to {subject}")
