import os

class Student:
    def __init__(self, name):
        self.name = name
        self.grades = {}

    def add_grade(self, subject, grade):
        if not (0 <= grade <= 100):
            raise ValueError("Grade must be between 0 and 100.")
        if subject not in self.grades:
            self.grades[subject] = []
        self.grades[subject].append(grade)

    def calculate_average(self):
        total_grades = sum(sum(grade_list) for grade_list in self.grades.values())
        num_grades = sum(len(grade_list) for grade_list in self.grades.values())
        return total_grades / num_grades if num_grades > 0 else None

    def get_subject_average(self, subject):
        if subject in self.grades and self.grades[subject]:
            return sum(self.grades[subject]) / len(self.grades[subject])
        return None

    def print_details(self):
        print(f"\n{self.name}'s Grades:")
        for subject, grade_list in self.grades.items():
            print(f"  {subject}: {grade_list}")
        average = self.calculate_average()
        if average is not None:
            print(f"  Average Grade: {average:.2f}")
        else:
            print("  Average Grade: N/A")


class GradeBook:
    def __init__(self):
        self.subjects = []
        self.students = {}

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def add_subject(self):
        subject = input("Enter a subject: ").strip()
        if not subject:
            print("Subject name cannot be empty.")
            return
        if subject in self.subjects:
            print(f"{subject} already exists.")
        else:
            self.subjects.append(subject)
            print(f"Subject {subject} has been added successfully.")

    def get_valid_grade(self, name, subject):
        while True:
            try:
                grade = float(input(f"Enter {name}'s grade for {subject}: "))
                if 0 <= grade <= 100:
                    return grade
                else:
                    print("Grade must be between 0 and 100.")
            except ValueError:
                print("Invalid input! Please enter a numeric value.")

    def add_student(self):
        if not self.subjects:
            print("No subjects available. Please add subjects first.")
            return
        
        name = input("Enter the student's name: ").strip()
        if not name:
            print("Student name cannot be empty.")
            return
        if name in self.students:
            print(f"{name} already exists.")
            return

        student = Student(name)
        for subject in self.subjects:
            grade = self.get_valid_grade(name, subject)
            if grade is not None:
                student.add_grade(subject, grade)

        self.students[name] = student
        print(f"Student {name} has been added.")

    def linear_search_student(self, name):
        student = self.students.get(name)
        if student:
            student.print_details()
        else:
            print(f"Student {name} not found in the system.")

    def update_student_grades(self, name):
        student = self.students.get(name)
        if not student:
            print(f"Student {name} not found.")
            return
        
        for subject in self.subjects:
            new_grade = self.get_valid_grade(name, subject)
            if new_grade is not None:
                student.add_grade(subject, new_grade)
        print(f"Grades updated for {name}.")

    def remove_student(self):
        name = input("Enter the student's name to remove: ").strip()
        if name in self.students:
            del self.students[name]
            print(f"Student {name} has been removed successfully.")
        else:
            print(f"{name} not found in the system.")

    def display_all_students(self):
        if not self.students:
            print("No students in the system.")
            return
        print("\nAll Students:")
        for student in self.students.values():
            student.print_details()

    def display_grade_summary(self):
        if not self.students:
            print("No students in the system.")
            return

        highest_grades = {subject: max([grade for student in self.students.values() for grade in student.grades.get(subject, [])], default="N/A") for subject in self.subjects}
        lowest_grades = {subject: min([grade for student in self.students.values() for grade in student.grades.get(subject, [])], default="N/A") for subject in self.subjects}

        print("\nSubject Grade Summary:")
        for subject in self.subjects:
            print(f"{subject}:")
            print(f"  Highest Grade: {highest_grades[subject]}")
            print(f"  Lowest Grade: {lowest_grades[subject]}")

    def view_grades_by_subject(self):
        subject = input("Enter the subject to view grades for: ").strip()
        if subject not in self.subjects:
            print(f"{subject} is not a valid subject.")
            return

        print(f"\nGrades for {subject}:")
        for student in self.students.values():
            if subject in student.grades:
                print(f"{student.name}: {student.grades[subject]}")

    def bubble_sort_by_name(self):
        student_list = list(self.students.values())
        n = len(student_list)
        
        for i in range(n):
            for j in range(0, n - i - 1):
                if student_list[j].name > student_list[j + 1].name:
                    student_list[j], student_list[j + 1] = student_list[j + 1], student_list[j]

        print("\nStudents sorted by name:")
        for student in student_list:
            print(student.name)

    def bubble_sort_by_average(self):
        student_list = list(self.students.values())
        n = len(student_list)

        for i in range(n):
            for j in range(0, n - i - 1):
                avg_j = student_list[j].calculate_average() or float('-inf')
                avg_j1 = student_list[j + 1].calculate_average() or float('-inf')
                
                if avg_j < avg_j1:
                    student_list[j], student_list[j + 1] = student_list[j + 1], student_list[j]

        print("\nStudents sorted by average grade:")
        for student in student_list:
            average = student.calculate_average()
            print(f"{student.name}: {average if average is not None else 'N/A'}")

    def view_readme(self):
        print(
            """
        GradeBook System
        ----------------
        
        The GradeBook system is a simple, command-line-based student management program that allows users to:
        
        - Add subjects
        - Add students and assign grades for each subject
        - View, update, and remove student records
        - Display all students' grades and overall summaries
        - Sort and search students by name or by average grade
        
        Menu Options:
        1. Add a Subject - Adds a new subject to the system.
        2. Add a Student - Creates a new student record with grades.
        3. Search for a Student by Name - Searches and displays a student's record.
        4. Update a Student's Grades - Allows updating a student's grades.
        5. Remove a Student - Deletes a student record from the system.
        6. Display All Students - Shows all student names, grades, and averages.
        7. Display Grade Summary - Shows the highest and lowest grades per subject.
        8. View Grades by Subject - Displays grades of all students in a subject.
        9. Sort Students by Name - Sorts students alphabetically by name.
        10. Sort Students by Average Grade - Sorts students by their average grade.
        11. View README - Displays this guide.
        12. Exit - Exits the GradeBook system.
        
        How to Use
Start the Program:

Run the program file, and you'll be presented with a menu to interact with the system.
Menu Options:

1. Add a Subject
Adds a new subject to the system. All students will be able to receive grades for this subject.
Input: Enter the subject name (e.g., "IDA", "DDD").
Note: Subjects cannot be empty or duplicated.

2. Add a Student
Creates a new student record.
Input: Enter the student's name, then input their grades for each subject.
Note: The grades must be numeric values between 0 and 100.

3. Search for a Student by Name
Searches for a student in the system by name and displays their details (subjects and grades).
Input: Enter the student's name.

4. Update a Student's Grades
Allows updating the grades of an existing student.
Input: Enter the student's name, followed by updated grades for each subject.

5. Remove a Student
Deletes a student record from the system.
Input: Enter the student's name to remove them.

6. Display All Students
Displays all student names, subjects, grades, and average grades.
Note: Students without grades will show "N/A" as their average grade.

7. Display Grade Summary
Shows the highest and lowest grades per subject across all students.

8. View Grades by Subject
Displays all student grades for a specific subject.
Input: Enter the subject name to see the list of grades by student.

9. Sort Students by Name
Sorts and displays students alphabetically by name.

10. Sort Students by Average Grade
Sorts and displays students by their average grade in descending order.
Note: Students without grades will appear at the bottom with "N/A" as their average grade.

11. Exit
Exits the program.
Example Usage
Adding a Subject:

Choose option 1 and add a subject like "IPP".
Adding a Student:

Choose option 2, add the student's name, and provide grades for each subject.
Searching for a Student:

Choose option 3 and enter the student's name. The system will display all grades and the average grade.
Updating a Student's Grades:

Choose option 4, enter the student’s name, and update their grades for each subject.
Viewing Sorted Students:

Choose options 9 or 10 to sort students by name or by average grade.
System Structure
Student Class:

add_grade: Adds a grade for a specified subject.
calculate_average: Calculates the student's average grade.
get_subject_average: Gets the average grade for a specified subject.
print_details: Displays the student’s grades and average.
GradeBook Class:

add_subject: Adds a new subject to the list of subjects.
add_student: Creates and adds a student with grades for each subject.
linear_search_student: Searches for a student by name.
update_student_grades: Updates grades for an existing student.
remove_student: Removes a student record.
display_all_students: Shows all student details.
display_grade_summary: Shows the highest and lowest grades by subject.
view_grades_by_subject: Shows grades of all students for a specified subject.
bubble_sort_by_name: Sorts students alphabetically by name.
bubble_sort_by_average: Sorts students by their average grade.
Notes
Grades should be between 0 and 100.
Each student must have a unique name.
Adding subjects first is necessary before adding students to assign grades.
Sorting by average grade places students with no grades at the bottom with "N/A" as their average.


Error Handling
Input validation is provided to ensure names and grades are correctly entered.
Grades outside the valid range (0-100) will be rejected.
The system will inform users when they attempt to search for or update a student who is not in the system.
        
        """)

    def menu(self):
        while True:
            self.clear_screen()
            print("\n" + "-" * 30 + " GRADEBOOK MENU " + "-" * 30)
            print("1. Add a subject")
            print("2. Add a student")
            print("3. Search for a student by name")
            print("4. Update a student's grades")
            print("5. Remove a student")
            print("6. Display all students")
            print("7. Display grade summary")
            print("8. View grades by subject")
            print("9. Sort students by name")
            print("10. Sort students by average grade")
            print("11. View README")
            print("12. Exit")
            choice = input("Enter your choice: ")

            if choice == '1':
                self.add_subject()
            elif choice == '2':
                self.add_student()
            elif choice == '3':
                name = input("Enter student's name to search: ").strip()
                self.linear_search_student(name)
            elif choice == '4':
                name = input("Enter student's name to update: ").strip()
                self.update_student_grades(name)
            elif choice == '5':
                self.remove_student()
            elif choice == '6':
                self.display_all_students()
            elif choice == '7':
                self.display_grade_summary()  
            elif choice == '8':
                self.view_grades_by_subject()
            elif choice == '9':
                self.bubble_sort_by_name()
            elif choice == '10':
                self.bubble_sort_by_average()
            elif choice == '11':
                self.view_readme()
            elif choice == '12':
                print("Exiting the GradeBook system.")
                break
            else:
                print("Invalid choice! Please enter a number from 1 to 12.")
            
            input("\nPress Enter to continue...")

# Instantiate GradeBook and start the program
gradebook = GradeBook()
gradebook.menu()
