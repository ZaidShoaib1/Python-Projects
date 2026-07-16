
"""
DSU Academic Management System
Covers:
Variables, Data Types, Type Casting, Operators, Conditions, Loops,
Functions, Lists, Tuples, Sets, Dictionaries, Strings, File Handling,
Classes, Objects, Constructors, Encapsulation, Inheritance,
Polymorphism, Abstraction, Stack, Queue, Linked List.
"""

import os
from abc import ABC, abstractmethod

# ---------------- FILE/FOLDER ----------------
DATA_FOLDER = "Data"
if not os.path.exists(DATA_FOLDER):
    os.mkdir(DATA_FOLDER)

# ---------------- OOP ----------------
class Person(ABC):
    def __init__(self, reg_id, name, program):
        self.reg_id = reg_id
        self.name = name
        self.program = program

    @abstractmethod
    def display(self):
        pass

class Student(Person):
    def __init__(self, reg_id, name, program, semester, cgpa, attendance, fee_status):
        super().__init__(reg_id, name, program)
        self.__semester = semester  # encapsulation
        self.cgpa = cgpa
        self.attendance = attendance
        self.fee_status = fee_status
        self.courses = []

    def get_semester(self):
        return self.__semester

    def display(self):
        print("="*50)
        print("🎓 STUDENT PROFILE")
        print(f"🆔 {self.reg_id}")
        print(f"👤 {self.name}")
        print(f"🎓 {self.program}")
        print(f"📚 Semester: {self.__semester}")
        print(f"📈 CGPA: {self.cgpa}")
        print(f"📅 Attendance: {self.attendance}%")
        print(f"💰 Fee: {self.fee_status}")
        print(f"📖 Courses: {', '.join(self.courses) if self.courses else 'None'}")
        print("="*50)

class RegularStudent(Student):
    def calculate_fee(self):
        return 10000

class GraduateStudent(Student):
    def calculate_fee(self):
        return 15000

# ---------------- DATA STRUCTURES ----------------
class Stack:
    def __init__(self):
        self.items = []
    def push(self, item):
        self.items.append(item)
    def pop(self):
        return self.items.pop() if self.items else None

class Queue:
    def __init__(self):
        self.items = []
    def enqueue(self, item):
        self.items.append(item)
    def dequeue(self):
        return self.items.pop(0) if self.items else None

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
    def add(self, data):
        node = Node(data)
        if not self.head:
            self.head = node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = node
    def show(self):
        temp = self.head
        while temp:
            print("📘", temp.data)
            temp = temp.next

# ---------------- STORAGE ----------------
students = [
    Student("DSU001","Zaid Bin Aijaz","BS-BAP",2,3.45,88,"Paid"),
    Student("DSU002","Zeeshan Khatri","BS-BAP",2,3.22,91,"Pending"),
    Student("DSU003","Ahmed Raza","BS-BAP",2,3.67,95,"Paid"),
    Student("DSU004","Muhamad Zaid Shoaib","BS-BAP",2,3.31,84,"Pending")
]

courses = []
course_set = set()
undo_stack = Stack()
waiting_queue = Queue()
attendance_history = LinkedList()

# ---------------- FUNCTIONS ----------------
def add_student():
    students.append(Student(
        input("Reg ID: "),
        input("Name: "),
        input("Program: "),
        int(input("Semester: ")),
        float(input("CGPA: ")),
        int(input("Attendance: ")),
        input("Fee Status (Paid/Pending): ")
    ))
    print("✅ Student Added")

def view_students():
    for s in students:
        s.display()

def search_student():
    print("1. Reg ID\n2. Name\n3. Program")
    c = input("Choice: ")
    found = False
    key = input("Enter Search Value: ").lower()
    for s in students:
        if (c=="1" and key==s.reg_id.lower()) or \
           (c=="2" and key in s.name.lower()) or \
           (c=="3" and key in s.program.lower()):
            s.display()
            found = True
    if not found:
        print("❌ Record Not Found In Database")

def delete_student():
    reg = input("Reg ID: ")
    for s in students:
        if s.reg_id == reg:
            students.remove(s)
            print("🗑 Student Deleted")
            return
    print("❌ Record Not Found")

def add_course():
    code = input("Course Code: ")
    title = input("Course Title: ")
    course = (code, title)   # tuple
    courses.append(course)
    course_set.add(title)    # set
    print("✅ Course Added")

def register_course():
    reg = input("Reg ID: ")
    for s in students:
        if s.reg_id == reg:
            course = input("Course: ")
            s.courses.append(course)
            undo_stack.push((reg, course))
            print("✅ Registered")
            return

def undo_registration():
    item = undo_stack.pop()
    if not item:
        print("❌ Nothing To Undo")
        return
    reg, course = item
    for s in students:
        if s.reg_id == reg and course in s.courses:
            s.courses.remove(course)
    print("↩ Registration Undone")

def update_cgpa():
    reg = input("Reg ID: ")
    for s in students:
        if s.reg_id == reg:
            s.cgpa = float(input("New CGPA: "))
            print("✅ Updated")

def update_attendance():
    reg = input("Reg ID: ")
    for s in students:
        if s.reg_id == reg:
            s.attendance = int(input("New Attendance: "))
            attendance_history.add(f"{s.name} -> {s.attendance}%")
            print("✅ Updated")

def update_fee():
    reg = input("Reg ID: ")
    for s in students:
        if s.reg_id == reg:
            s.fee_status = input("Paid/Pending: ")
            print("✅ Updated")

def dashboard():
    if not students:
        return
    avg = round(sum(s.cgpa for s in students)/len(students),2)
    paid = len([s for s in students if s.fee_status=="Paid"])
    print(f"👨‍🎓 Total Students: {len(students)}")
    print(f"📈 Average CGPA: {avg}")
    print(f"💰 Paid Fees: {paid}")

def save_students():
    folder = input("Folder Path (blank=Data): ").strip()
    if not folder:
        folder = DATA_FOLDER
    os.makedirs(folder, exist_ok=True)
    file = os.path.join(folder, "students.txt")
    with open(file,"w") as f:
        for s in students:
            f.write(f"{s.reg_id},{s.name},{s.program},{s.cgpa}\n")
    print("💾 Saved To:", file)

def read_students():
    try:
        print(open(os.path.join(DATA_FOLDER,"students.txt")).read())
    except:
        print("❌ File Not Found")

def append_log():
    file = os.path.join(DATA_FOLDER,"log.txt")
    with open(file,"a") as f:
        f.write("System Accessed\n")
    print("✅ Log Appended:", file)

def delete_record_file():
    reg = input("Reg ID: ")
    file = os.path.join(DATA_FOLDER,"students.txt")
    try:
        with open(file,"r") as f:
            lines = f.readlines()
        with open(file,"w") as f:
            for line in lines:
                if reg not in line:
                    f.write(line)
        print("🗑 Record Removed")
    except:
        print("❌ File Not Found")

# ---------------- MENU ----------------
while True:
    print("\n🎓 DSU ACADEMIC MANAGEMENT SYSTEM")
    print("1️⃣ Student Management")
    print("2️⃣ Course Management")
    print("3️⃣ Academic Records")
    print("4️⃣ Data Structures")
    print("5️⃣ Reports & Files")
    print("6️⃣ Exit")

    m = input("Choice: ")

    if m=="1":
        print("1 Add 2 View 3 Search 4 Delete")
        c=input("Choice: ")
        if c=="1": add_student()
        elif c=="2": view_students()
        elif c=="3": search_student()
        elif c=="4": delete_student()

    elif m=="2":
        print("1 Add Course 2 Register 3 Undo")
        c=input("Choice: ")
        if c=="1": add_course()
        elif c=="2": register_course()
        elif c=="3": undo_registration()

    elif m=="3":
        print("1 CGPA 2 Attendance 3 Fee")
        c=input("Choice: ")
        if c=="1": update_cgpa()
        elif c=="2": update_attendance()
        elif c=="3": update_fee()

    elif m=="4":
        print("1 Queue Entry 2 Process Queue 3 Show Attendance History")
        c=input("Choice: ")
        if c=="1":
            waiting_queue.enqueue(input("Student Name: "))
        elif c=="2":
            print("Processed:", waiting_queue.dequeue())
        elif c=="3":
            attendance_history.show()

    elif m=="5":
        print("1 Dashboard 2 Save 3 Read 4 Append Log 5 Delete File Record")
        c=input("Choice: ")
        if c=="1": dashboard()
        elif c=="2": save_students()
        elif c=="3": read_students()
        elif c=="4": append_log()
        elif c=="5": delete_record_file()

    elif m=="6":
        break
