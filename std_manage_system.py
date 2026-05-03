#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import streamlit as st

# Custom background and styling
st.markdown("""
<style>
.stApp {
    background-color: #D2B48C;
}

h1, h2, h3, label, p, div, span {
    color: #2F1B0C !important;
}

section[data-testid="stSidebar"] {
    background-color: #C19A6B;
}

.stButton > button {
    background-color: #8B5E3C;
    color: white;
    border-radius: 8px;
    border: none;
}

.stButton > button:hover {
    background-color: #6F4E37;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# Same logic as your original code, only Streamlit is used for GUI

class Student:

   def __init__(self, name, roll_no, marks1, marks2):
          self.name = name
          self.roll_no = roll_no
          self.marks1 = marks1
          self.marks2 = marks2

   def accept(self, name, roll_no, m1, m2):

       if self.search(roll_no) is not None:
             st.warning("Roll number already exists! Student not added.")
             return

       new_student = Student(name, roll_no, m1, m2)
       student_list.append(new_student)

       st.success("Student added successfully")


   def display(self, stu):

       percentage = (stu.marks1 + stu.marks2) / 2

       st.write("Name :", stu.name)
       st.write("Roll_no :", stu.roll_no)
       st.write("Marks 1 :", stu.marks1)
       st.write("Marks 2 :", stu.marks2)
       st.write("Percentage :", percentage)

       if percentage >= 90:
            st.write("Grade : A+")
       elif percentage >= 80:
            st.write("Grade : A")
       elif percentage >= 70:
            st.write("Grade : B")
       else:
           st.write("Grade : C")

       st.write("--------------------------")


   def display_all(self):

       if len(student_list) == 0:
          st.warning("No student record found")
          return

       st.subheader("List of Students")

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
            st.warning("Student not found by name")


   def delete(self, rn):

       index = self.search(rn)

       if index is not None:
           del student_list[index]
           st.success("Student deleted successfully!")
       else:
           st.warning("Student not found")


   def update(self, rn, new_name, new_roll, new_m1, new_m2):

       index = self.search(rn)

       if index is not None:

           if new_roll != rn and self.search(new_roll) is not None:
              st.warning("New roll number already exists! Update cancelled.")
              return

           student_list[index].name = new_name
           student_list[index].roll_no = new_roll
           student_list[index].marks1 = new_m1
           student_list[index].marks2 = new_m2

           st.success("Student updated successfully!")

       else:
          st.warning("Student not found")


   def total_students(self):

       st.info(f"Total number of students : {len(student_list)}")


   def topper(self):

      if len(student_list) == 0:
         st.warning("No students available")
         return

      top_student = student_list[0]
      highest_marks = top_student.marks1 + top_student.marks2

      for stu in student_list:
          total = stu.marks1 + stu.marks2

          if total > highest_marks:
               top_student = stu
               highest_marks = total

      st.subheader("Topper Student Details")
      self.display(top_student)


if "student_list" not in st.session_state:
    st.session_state.student_list = []

student_list = st.session_state.student_list
obj = Student('', 0, 0, 0)

st.title("Student Management System")

menu = st.sidebar.selectbox(
    "Choose Operation",
    [
        "Accept Student Details",
        "Display All Students",
        "Search Student by Roll Number",
        "Search Student by Name",
        "Delete Student",
        "Update Student Details",
        "Total Students Count",
        "Show Topper Student"
    ]
)

if menu == "Accept Student Details":
    name = st.text_input("Enter Name")
    roll = st.number_input("Enter Roll No", min_value=0, step=1)
    m1 = st.number_input("Enter Marks 1", min_value=0, step=1)
    m2 = st.number_input("Enter Marks 2", min_value=0, step=1)

    if st.button("Add Student"):
        obj.accept(name, roll, m1, m2)

elif menu == "Display All Students":
    obj.display_all()

elif menu == "Search Student by Roll Number":
    roll = st.number_input("Enter Roll No to Search", min_value=0, step=1, key="search")
    if st.button("Search"):
        s = obj.search(roll)
        if s is not None:
            st.success("Student Found")
            obj.display(student_list[s])
        else:
            st.warning("Student not found")

elif menu == "Search Student by Name":
    name = st.text_input("Enter Name to Search")
    if st.button("Search by Name"):
        obj.search_by_name(name)

elif menu == "Delete Student":
    roll = st.number_input("Enter Roll No to Delete", min_value=0, step=1, key="delete")
    if st.button("Delete"):
        obj.delete(roll)

elif menu == "Update Student Details":
    roll = st.number_input("Enter Existing Roll No", min_value=0, step=1, key="old_roll")
    new_name = st.text_input("Enter New Name")
    new_roll = st.number_input("Enter New Roll No", min_value=0, step=1, key="new_roll")
    new_m1 = st.number_input("Enter New Marks 1", min_value=0, step=1, key="m1")
    new_m2 = st.number_input("Enter New Marks 2", min_value=0, step=1, key="m2")

    if st.button("Update"):
        obj.update(roll, new_name, new_roll, new_m1, new_m2)

elif menu == "Total Students Count":
    obj.total_students()

elif menu == "Show Topper Student":
    obj.topper()

