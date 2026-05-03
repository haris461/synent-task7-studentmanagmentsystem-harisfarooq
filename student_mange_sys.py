class Student:

   def __init__(self,name,roll_no,marks1,marks2):
          self.name = name
          self.roll_no = roll_no
          self.marks1 = marks1
          self.marks2 = marks2

   def accept(self,name,roll_no,m1,m2):


       if self.search(roll_no) is not None:
             print("Roll number already exists! Student not added.\n")
             return

       new_student=Student(name,roll_no,m1,m2)
       student_list.append(new_student)

       print("student added successfully\n")


   def display(self,stu):

       percentage=(stu.marks1+stu.marks2)/2

       print("Name :",stu.name)
       print("Roll_no :" , stu.roll_no)
       print("Marks 1 :" ,stu.marks1 )
       print("Marks 2 :", stu.marks2)
       print("percentage :" , percentage)

       if percentage >= 90:
            print("Grade      : A+")
       elif percentage >= 80:
            print("Grade      : A")
       elif percentage >= 70:
            print("Grade      : B")
       else:
           print("Grade      : C")

       print("--------------------------")


   def display_all(self):

       if len(student_list)== 0:
          print("No student record founded\n")
          return

       print("list of students\n")

       for i in range(len(student_list)):
          self.display(student_list[i])

   def search(self, rn):

    for i in range(len(student_list)):
        if student_list[i].roll_no == rn:
           return i

        return None
   def search_by_name(self, name):
        found = False
        for i in range(len(student_list)):
            if student_list[i].name.lower() == name.lower():
                self.display(student_list[i])
                found = True

        if not found:
            print("Student not found by name.\n")

   def delete(self, rn):

       index = self.search(rn)

       if index is not None:
           del student_list[index]
           print("Student deleted successfully!\n")
       else:
           print("Student not found.\n")

   def update(self, rn):

       index = self.search(rn)

       if index is not None:
           print("Enter New Details")

           new_name = input("Enter New Name: ")
           new_roll = int(input("Enter New Roll No: "))
           new_m1 = int(input("Enter New Marks 1: "))
           new_m2 = int(input("Enter New Marks 2: "))

           if new_roll != rn and self.search(new_roll) is not None:
              print("New roll number already exists! Update cancelled.\n")
              return

           student_list[index].name = new_name
           student_list[index].roll_no = new_roll
           student_list[index].marks1 = new_m1
           student_list[index].marks2 = new_m2

           print("Student updated successfully!\n")

       else:
          print("Student not found.\n")


   def total_students(self):

       print("Total number of students :", len(student_list))


   def topper(self):

      if len(student_list) == 0:
         print("No students available.\n")
         return

      top_student = student_list[0]
      highest_marks = top_student.marks1 + top_student.marks2

      for stu in student_list:
          total = stu.marks1 + stu.marks2

          if total > highest_marks:
               top_student = stu
               highest_marks = total

      print("Topper Student Details")
      self.display(top_student)

student_list = []

obj = Student('', 0, 0, 0)

while True:
    print("\n===== Student Management System =====")
    print("1. Accept Student Details")
    print("2. Display All Students")
    print("3. Search Student by Roll Number")
    print("4. Search Student by Name")
    print("5. Delete Student")
    print("6. Update Student Details")
    print("7. Total Students Count")
    print("8. Show Topper Student")
    print("9. Exit")

    try:
        ch = int(input("Enter your choice: "))

        if ch == 1:
            name = input("Enter Name: ")
            roll = int(input("Enter Roll No: "))
            m1 = int(input("Enter Marks 1: "))
            m2 = int(input("Enter Marks 2: "))
            obj.accept(name, roll, m1, m2)
        elif ch == 2:
            obj.display_all()

        elif ch == 3:
            roll = int(input("Enter Roll No to Search: "))
            s = obj.search(roll)
            if s is not None:
                print("Student Found:\n")
                obj.display(student_list[s])
            else:
                print("Student not found.\n")

        elif ch == 4:
            name = input("Enter Name to Search: ")
            obj.search_by_name(name)

        elif ch == 5:
            roll = int(input("Enter Roll No to delete: "))
            obj.delete(roll)

        elif ch == 6:
            roll = int(input("Enter Roll No to Update: "))
            obj.update(roll)
        elif ch == 7:
            obj.total_students()

        elif ch == 8:
            obj.topper()

        elif ch == 9:
            print("Thank You!")
            break

        else:
            print("Invalid Choice. Please try again.\n")

    except ValueError:
        print("Invalid input! Please enter correct values.\n")