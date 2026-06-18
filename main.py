from database import get_all_students,search_student,save_student,update_student,delete_student
from student import Student

def main_menu():
    while True:
        try:
            print("\nStudent Manangement System")
            print("----------------------------")
            print("1. Add Students")
            print("2. View All Students")
            print("3. Search Student by Roll No")
            print("4. Update Student")
            print("5. Delete Student")
            print("6. Exit")

            choice = int(input("Enter your choice: "))

            if choice == 1:
                name = input("Enter Name: ")
                roll = int(input("Enter roll Number: "))
                marks = float(input("Enter marks: "))
                save_student(Student(name,roll,marks))
                print("Student added Successfully.")

            elif choice == 2:
                students = get_all_students()
                if len(students)==0:
                    print("There are no students currently.")
                else:
                    for student in students:
                        print(f"Name: {student['name']}, Roll: {student['roll']}, Marks: {student['marks']}")


            elif choice == 3:
                roll = int(input("Enter the roll number you want to search: "))
                student = search_student(roll)
                if student:
                    print(f"Name: {student['name']}, Roll no: {student['roll']}, Marks: {student['marks']}")
                else:
                    print(f"Student with roll no {roll} not found")


            elif choice == 4:
                roll = int(input("Enter roll no to update: "))
                new_name = input("Enter new name: ")
                new_marks = float(input("Enter new marks: "))
                update_student(roll,new_name,new_marks)
                print("Studnet profile updated successfully.")


            elif choice == 5:
                roll = int(input("Enter roll no to delete: "))
                if delete_student(roll):
                    print("Student deleted successfully.")
                else :
                    print("Student not found.")

            elif choice == 6:
                print("Thank you for using Student Management System.")
                break

            else :
                print("Invalid choice! Please enter a no between 1 and 6")
        except ValueError:
            print("Please Enter a number.")

if __name__ == "__main__":
    main_menu()
