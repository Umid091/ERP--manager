from itertools import count
from mimetypes import inited
from operator import index
from tokenize import group


class Student:
    def __init__(self,name,phone,age,email):
        self.name=name
        self.phone=phone
        self.age=age
        self.email=email

class Group:
    def __init__(self,title,profession):
        self.title=title
        self.profession=profession
        self.student=[]

    def add_student(self):
        name=input("name:")
        phone=input("phone:")
        age=input("age:")
        email=input("email:")
        student=Student(name,phone,age,email)
        self.student.append(student)

    def view_student(self):
        count=0
        for item in self.student:
            count+=1
            print(f"{count}. name:{item.name}, phone:{item.phone} , age:{item.age}, email:{item.email}")
s=Group("di","dasturiy")
class OTM:
    def __init__(self,title):
        self.title=title
        self.groups=[]
    def add_group(self):
        title=input("title:")
        profession=input("profession:")
        group=Group(title,profession)
        self.groups.append(group)

    def view_group(self):
        count=0
        for item in self.groups:
            print(f"{count}.title:{item.title},profession:{item.profession}")


class ERP:
    def __init__(self):
        self.title="ERP"
        self.otms=[]

    def add_otm(self):
        title=input("title:")
        otm=OTM(title)
        self.otms.append(otm)

    def view_otms(self):
        count=0
        for item in self.otms:
            count+=1
            print(f'{count}.title:{item.title}')


erp=ERP()

def group_manger(group:Group):
    while True:
        kod=input("1.add student \n 2.view student \n 3.one_student \n 4.break:")
        if kod=="1":
            print("=========")
            group.add_student()

        elif kod=="2":
            print("=========")
            group.view_student()
            print("--------------")
        elif kod == "3":
            group.view_student()
            st_id = int(input("student_id: "))
            st = group.student[st_id - 1]
            print(f"\n--- Bitta student ---")
            print(f"name: {st.name},phone: {st.phone},age: {st.age},email: {st.email}")



        else:
            break

# group_manger(s)


def otm_manager(otm: OTM):
    while True:
        kod = input("1.add group\n2.view groups\n3.group detail\n4.break: ")

        if kod == "1":
            otm.add_group()

        elif kod == "2":
            otm.view_group()

        elif kod == "3":
            otm.view_group()
            idx = int(input("group_id: "))

            if 0 <= idx-1 < len(otm.groups):
                group_manger(otm.groups[idx-1])
            else:
                print("Bunday group yo‘q!")

        else:
            break

def erp_manger(ep: ERP):
    while True:
        kod = input("1.add otm\n2.view otms\n3.otm detail\n4.break: ")

        if kod == "1":
            ep.add_otm()

        elif kod == "2":
            ep.view_otms()

        elif kod == "3":
            ep.view_otms()
            index = int(input("otm_id: "))
            otm = ep.otms[index - 1]

            otm_manager(otm)

        else:
            break
erp_manger(erp)