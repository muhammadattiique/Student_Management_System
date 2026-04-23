import random
import string

class Student_Management:

    def generate_password(self):
        characters = string.ascii_letters + string.digits
        return ''.join(random.choice(characters) for _ in range(6))

    def Add_Student(self):
        print("\n===== ADD STUDENT =====")
        id = int(input("Enter Student ID :- "))
        name = input("Enter Student Name :- ")
        age = int(input("Enter Student Age :- "))
        grade = int(input("Enter Student Grade :-"))

        password = self.generate_password()

        file = open("Student_Records.txt", 'a')
        file.write(f"{id}\t\t\t{name}\t\t\t{age}\t\t\t{grade}\t\t\t{password}\n")
        file.close()

        print("\n✅ Student Record Inserted Successfully!")
        print(f"🔐 Generated Password: {password}")

    def Display_Student(self):
        print("\n===== STUDENT RECORDS =====")
        with open("Student_Records.txt", 'r') as file:
            lines = file.readlines()

        for line in lines:
            print(line.strip())

    def Update_Student(self, id):
        print("\n===== UPDATE STUDENT =====")
        updated = False

        with open("Student_Records.txt", 'r') as file:
            lines = file.readlines()

        with open("Student_Records.txt", 'w') as file:
            for line in lines:
                if line.startswith(str(id)):
                    name = input("Enter New Name :- ")
                    age = int(input("Enter New Age :- "))
                    grade = int(input("Enter New Grade :-"))

                    password = line.split()[-1]

                    file.write(f"{id}\t\t\t{name}\t\t\t{age}\t\t\t{grade}\t\t\t{password}\n")
                    updated = True
                    print(f"\n✅ Student ID {id} Updated Successfully!")
                else:
                    file.write(line)

        if not updated:
            print(f"\n❌ Student ID {id} Not Found!")

    def Search_Student(self, id):
        print("\n===== SEARCH STUDENT =====")
        found = False

        with open("Student_Records.txt", 'r') as file:
            lines = file.readlines()

        for line in lines:
            if line.startswith(str(id)):
                print("\n🔍 Record Found:")
                print(line.strip())
                found = True

        if not found:
            print(f"\n❌ Student ID {id} Not Found!")

    def Delete_Student(self, id):
        print("\n===== DELETE STUDENT =====")
        deleted = False

        with open("Student_Records.txt", 'r') as file:
            lines = file.readlines()

        with open("Student_Records.txt", 'w') as file:
            for line in lines:
                if not line.startswith(str(id)):
                    file.write(line)
                else:
                    deleted = True

        if deleted:
            print(f"\n🗑️ Student ID {id} Deleted Successfully!")
        else:
            print(f"\n❌ Student ID {id} Not Found!")

    def Add_Courses(self, num, grade):
        print("\n===== ADD COURSES =====")
        file = open("Course_Detail.txt", 'a')
        c = []
        for i in range(num):
            course = input(f"Enter Course {i+1} :- ")
            c.append(course)

        line = str(grade) + "\t\t\t" + "\t\t\t".join(c) + "\n"
        file.write(line)

        file.close()
        print("\n✅ Courses Added Successfully!")

    def View_Courses(self):
        print("\n===== ALL COURSES =====")
        with open("Course_Detail.txt", 'r') as file:
            lines = file.readlines()

        for line in lines:
            print(line.strip())

    def Add_Attendance(self):
        print("\n===== ADD ATTENDANCE =====")
        id = input("Enter Student ID :- ")
        total = int(input("Total Classes :- "))
        attended = int(input("Attended Classes :- "))

        percentage = (attended / total) * 100

        file = open("Attendance.txt", 'a')
        file.write(f"{id}\t\t\t{total}\t\t\t{attended}\t\t\t{percentage:.2f}\n")
        file.close()

        print("\n✅ Attendance Added Successfully!")

    def Add_Result(self):
        print("\n===== ADD RESULT =====")
        id = input("Enter Student ID :- ")
        subjects = int(input("Number of Subjects :- "))

        total_marks = 0

        for i in range(subjects):
            marks = int(input(f"Enter Marks for Subject {i+1} :- "))
            total_marks += marks

        percentage = total_marks / subjects

        file = open("Result.txt", 'a')
        file.write(f"{id}\t\t\t{total_marks}\t\t\t{percentage:.2f}\n")
        file.close()

        print("\n✅ Result Added Successfully!")


class Student:

    def View_Profile(self, id):
        print("\n===== YOUR PROFILE =====")
        with open("Student_Records.txt", 'r') as file:
            lines = file.readlines()

        for line in lines:
            if line.startswith(str(id)):
                print(line.strip())

    def Change_Password(self, id, password, new_password):
        print("\n===== CHANGE PASSWORD =====")
        Changed = False

        with open("Student_Records.txt", 'r') as file:
            lines = file.readlines()

        with open("Student_Records.txt", 'w') as file:
            for line in lines:
                if line.startswith(str(id)) and line.split()[-1] == password:
                    parts = line.split()
                    parts[-1] = new_password
                    line = "\t\t\t".join(parts) + "\n"
                    Changed = True
                    file.write(line)
                    print("\n✅ Password Changed Successfully!")
                else:
                    file.write(line)

        if not Changed:
            print("\n❌ Invalid Credentials!")

    def View_Courses(self, id):
        print("\n===== YOUR COURSES =====")
        grade = None

        with open("Student_Records.txt", 'r') as file:
            lines = file.readlines()

        for line in lines:
            if line.startswith(str(id)):
                parts = line.split()
                grade = parts[3]
                break

        if grade is None:
            print("❌ Student not found!")
            return

        with open("Course_Detail.txt", 'r') as file:
            lines = file.readlines()

        for line in lines:
            if line.startswith(str(grade)):
                print("\n📚 Courses for your grade:")
                print(line.strip())
                return

        print("❌ No courses found!")

    def View_Attendance(self, id):
        print("\n===== YOUR ATTENDANCE =====")
        with open("Attendance.txt", 'r') as file:
            lines = file.readlines()

        for line in lines:
            if line.startswith(str(id)):
                print(line.strip())
                return

        print("❌ No attendance record found!")

    def View_Result(self, id):
        print("\n===== YOUR RESULT =====")
        with open("Result.txt", 'r') as file:
            lines = file.readlines()

        for line in lines:
            if line.startswith(str(id)):
                print(line.strip())
                return

        print("❌ No result record found!")


# ---------------- MAIN SYSTEM ----------------

print("\n========= STUDENT MANAGEMENT SYSTEM =========")
print("1. Admin Panel")
print("2. Student Panel")

choice = int(input("\nEnter Your Choice :- "))

Management = Student_Management()
Student = Student()
counter = 1

# ---------------- ADMIN PANEL ----------------

if choice == 1:
    print("\n===== ADMIN LOGIN =====")

    while counter <= 3:
        username = input("Username :- ")
        password = input("Password :- ")

        if username.lower() == 'admin' and password == 'admin123':

            print("\n✅ Login Successful!")

            while True:
                print("\n===== ADMIN PANEL =====")
                print("1. Add Student")
                print("2. Update Student")
                print("3. Delete Student")
                print("4. Display Students")
                print("5. Search Student")
                print("6. Add Courses")
                print("7. View Courses")
                print("8. Add Attendance")
                print("9. Add Result")
                print("10. Exit")

                choice1 = int(input("\nEnter Your Choice :- "))

                if choice1 == 1:
                    Management.Add_Student()
                elif choice1 == 2:
                    Management.Update_Student(input("Enter ID :- "))
                elif choice1 == 3:
                    Management.Delete_Student(input("Enter ID :- "))
                elif choice1 == 4:
                    Management.Display_Student()
                elif choice1 == 5:
                    Management.Search_Student(input("Enter ID :- "))
                elif choice1 == 6:
                    Management.Add_Courses(int(input("Number :- ")), int(input("Grade :- ")))
                elif choice1 == 7:
                    Management.View_Courses()
                elif choice1 == 8:
                    Management.Add_Attendance()
                elif choice1 == 9:
                    Management.Add_Result()
                elif choice1 == 10:
                    break
                else:
                    print("❌ Invalid Choice!")

            break
        else:
            print(f"❌ Wrong Credentials! Attempts Left: {3 - counter}")
            counter += 1

    if counter > 3:
        print("\n⛔ System Locked!")

# ---------------- STUDENT PANEL ----------------

elif choice == 2:
    print("\n===== STUDENT LOGIN =====")

    count = 1

    while count <= 3:
        id = input("Student ID :- ")
        password = input("Password :- ")

        found = False

        with open("Student_Records.txt", 'r') as file:
            lines = file.readlines()

        for line in lines:
            parts = line.split()
            if line.startswith(str(id)) and parts[-1] == password:
                print(f"\n✅ Welcome {parts[1]}")
                found = True

                print("\n===== STUDENT PANEL =====")
                print("1. View Profile")
                print("2. View Result")
                print("3. Change Password")
                print("4. View Attendance")
                print("5. View Courses")
                print("6. Logout")

                ch = int(input("\nEnter Your Choice :- "))

                if ch == 1:
                    Student.View_Profile(id)
                elif ch == 2:
                    Student.View_Result(id)
                elif ch == 3:
                    Student.Change_Password(int(input("ID :- ")), input("Old :- "), input("New :- "))
                elif ch == 4:
                    Student.View_Attendance(id)
                elif ch == 5:
                    Student.View_Courses(id)

                break

        if found:
            break
        else:
            print(f"❌ Invalid! Attempts Left: {3 - count}")
            count += 1

    if count > 3:
        print("\n⛔ System Locked!")