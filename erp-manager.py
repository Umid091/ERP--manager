import re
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




        if (
                    re.fullmatch(r"^[a-zA-Z0-9_-]{3,15}$", name) and
                    re.fullmatch(r"^\+?\d{9,15}$", phone) and
                    re.fullmatch(r"\d{2}", age) and
                    re.fullmatch(r"[^@ \t\r\n]+@[^@ \t\r\n]+\.[^@ \t\r\n]+", email)
        ):

            student = Student(name, phone, age, email)
            self.student.append(student)
            print("✔ Student muvaffaqiyatli qo'shildi!")
        else:
             print("❌ Xato! Ma'lumotlar noto'g'ri formatda!")



    def view_student(self):
        count=0
        for item in self.student:
            count+=1
            print(f"{count}. name:{item.name}, phone:{item.phone} , age:{item.age}, email:{item.email}")

    def update_student(self):
        name = input("Yangilamoqchi bo'lgan student name>> ")

        for st in self.student:
            if st.name == name:

                new_name=input("new_name (Enter bosilsa o‘zgarmaydi): ")
                new_phone=input("new_phone (Enter bosilsa o‘zgarmaydi): ")
                new_age=input("new_age (Enter bosilsa o‘zgarmaydi): ")
                new_email=input("new_email (Enter bosilsa o‘zgarmaydi): ")


                if (
                        (new_name == "" or re.fullmatch(r"^[a-z0-9_-]{3,15}$", new_name)) and
                        (new_phone == "" or re.fullmatch(r"\d{9}", new_phone)) and
                        (new_age == "" or re.fullmatch(r"\d{2}", new_age)) and
                        (new_email == "" or re.fullmatch(r"[^@ \t\r\n]+@[^@ \t\r\n]+\.[^@ \t\r\n]+", new_email))
                ):


                    if new_name != "":
                        st.name = new_name

                    if new_phone != "":
                        st.phone = new_phone

                    if new_age != "":
                        st.age = int(new_age)

                    if new_email != "":
                        st.email = new_email

                    print(f"{name} student ma'lumotlari yangilandi!!!!!!!")
                    return

                else:
                    print("❌ Kiritilgan ma'lumotlarda xatolik bor!!")
                    return

        print("❌ Bunday student topilmadi!!!!!!")
    def delete_student(self):
        name=input("O'chirmoqchi bo'lgan student nameni kirting:")
        for i in self.student:
            if i.name==name:
                self.student.remove(i)
                return print(f"name:{name} nomli student o'chirildi")
            else:
               return print("❌bunday nameli student topilmadi")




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
        kod=input("1.add student \n 2.update_student \n 3.delete_student \n 4.view_student \n 5.one_student:")
        if kod=="1":
            print("=========")
            group.add_student()
        elif kod=="2":
            print("============")
            group.update_student()
            print("---------------")
        elif kod=='3':
            print("================")
            group.delete_student()
            print("------------------")


        elif kod=="4":
            print("=========")
            group.view_student()
            print("--------------")
        elif kod == "5":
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