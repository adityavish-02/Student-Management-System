import json

def save_student(student):
    student = student.to_dict()

    try:
        with open("students.json","r") as f:
            students = json.load(f)
    except (FileNotFoundError,json.JSONDecodeError):
        students = []

    students.append(student)

    with open("students.json","w") as f:
        json.dump(students,f,indent=4)



def get_all_students():
    with open("students.json","r") as f:
        students = json.load(f)

    return students

def search_student(roll):
    students = get_all_students()
    for student in students:
        if student["roll"]== roll:
            return student
        
    return None

def update_student(roll, new_name, new_marks):
    students = get_all_students()
    for student in students:
        if student["roll"]==roll:
            student["name"]= new_name
            student["marks"]=new_marks

    with open("students.json","w") as f:
        json.dump(students,f,indent=4)

    return students


def delete_student(roll):
    students = get_all_students()
    update_student = [student for student in students if student['roll'] != roll]

    with open("students.json","w") as f:
        json.dump(update_student,f,indent=4)

    return True if len(students) != len(update_student) else False
    
        
