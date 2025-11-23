class Person:
    def __init__(self,name, phone,age):
        self.name=name
        self.phone=phone
        self.age=age

    def show(self):
        print(f"name:{self.name} phone:{self.phone} age:{self.age}")

class Student(Person):
    def __init__(self,name ,phone, age,student,group_id):
        super().__init__(name,phone,age)
        self.student=student
        self.group_id=group_id

    def show(self):
        print(f"name:{self.name} student_id:{self,studen_id})
