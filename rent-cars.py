from codecs import backslashreplace_errors
from itertools import count
from tabnanny import Whitespace


class Car:
        def __init__(self, name, year,car_number, price_one_day):
            self.name = name
            self.year = year
            self.car_number=car_number
            self.price_one_day = price_one_day
            self.is_rented = False

class User:
        def __init__(self, name,phone,age,salary):
            self.name=name
            self.phone=phone
            self.age=age
            self.salary=salary
            self.rented_cars = []


class RentCompany:
        def __init__(self):
            self.balance = 0
            self.cars = []
            self.rented_cars = []

        def add_car(self):
            name = input("neme:")
            year = input("year:")
            price_one_day = int(input("price_one_day:"))
            car_number=input("car_number:")
            car1=Car(name,year,car_number,price_one_day)
            self.cars.append(car1)
            print(f"✔🚗 {car1.name} qo'shildi bazamizga!!")


        def update_car(self):
            name=input("update qilmoqchi car name ni kiriting!!")
            for i in self.cars:
                if i.name==name:
                    update_sarch=input("car ning nimasini o'zgartirmoqchisiz?  name / year / price_one_day / car_number : ")

                    if update_sarch=='name':
                        new_name=input("new_name:")
                        i.name=new_name
                        return print("✔ Nom yangilandi!")
                    elif update_sarch=='year':
                        new_year=input('new_year:')
                        i.year=new_year
                        return print("✔ Year yangilandi!")
                    elif update_sarch=='price_one_day':
                        new_price_one_day=input('new price_one_day:')
                        i.price_one_day=new_price_one_day
                        return print("✔ Price_one_day yangilandi!")
                    elif update_sarch=='car_number':
                        new_car_number=input("new car_number:")
                        i.car_number=new_car_number
                        return print('✔ Car_number yangilandi!')
                    else:
                        return print("❌Tanlovda xatolik bolyapdi!!")

            print('❌ Bunday mashina mavjud emas!!')

        def show_cars(self):
            if not self.cars:
                print("❌ Bazada mashinalar yo'q hali!!!")
                return

            print("===== Mavjud mashinalar =====")
            count=1
            for i in self.cars:
                print(
                    f'{count}. name: {i.name} | year: {i.year} | car_number: {i.car_number} | price_one_day: {i.price_one_day}')
                count+=1

        def show_all_cars(self):

            if not self.cars:
                print("🚗 Mashinalar bazasi bo'sh!")
            else:
                print("\n===== Barcha mashinalar =====")
                count = 1
                for car in self.cars:
                    print(f"{count}. {car.name} | {car.year} | {car.car_number} | {car.price_one_day}$")
                    count += 1

            # ---- Ijaraga berilgan mashinalar ----
            if not self.rented_cars:
                print("\n 🚘 Ijaradagi mashinalar bo'sh!")
            else:
                print("\n🚗 ===== Ijaraga berilgan mashinalar =====")
                count = 1
                for car in self.rented_cars:
                    print(f"{count}. {car.name} | {car.year} | {car.car_number} | {car.price_one_day}$")
                    count += 1

        def rend_cars(self):
            car_name=input('Ijaraga bermoqchi bolgan ashina nomni tanlang>>')
            for i in self.cars:
                if car_name==i.name:
                    if i.is_rented==False:

                        name = input("User ismini kiriting: ")
                        phone = input("User telefon raqami: ")
                        age = int(input("User yoshi: "))
                        salary = int(input("User oyligi (salary): "))

                        user = User(name, phone, age, salary)
                        days = int(input("Necha kunga ijaraga berilsin: "))
                        total_price=days*i.price_one_day
                        if user.salary>total_price:
                            i.is_rented=True
                            user.rented_cars.append(i)
                            self.rented_cars.append(i)
                            self.balance += total_price
                            print("\n ✔ 🚗 Ijara muvaffaqiyatli amalga oshirildi!")
                            print("===== 🦸KIM OLGANligi HAQIDA MA'LUMOT =====")
                            print(f"Ismi: {user.name} ")
                            print(f"Telefon: {user.phone}")
                            print(f"Yoshi: {user.age}")
                            print(f"Oyligi: {user.salary}")
                            print(f"Olgan mashinasi: {i.name}")
                            print(f"Kuni: {days} kun")
                            print(f"To'lagani: {total_price} so'm")
                            return
                        else:
                            return print("❌User ning oyligi yetmaydi")
                    else:
                        return print("❌Mashina allaqachon ijara berilgan>>")
            print(f"❌Bunday mashina yo'q")


        def return_car(self):
            car_name = input("Qaysi mashina qaytarilmoqda: ")

            for i in self.rented_cars:
                if i.name == car_name:

                    i.is_rented=False
                    self.rented_cars.remove(i)

                    print("✔ Mashina muvaffaqiyatli qaytarib olindi!")
                    print(f"Qaytarilgan mashina: {i.name}")
                    return

            print("❌ Bu mashina ijaraga berilmagan yoki mavjud emas!")


        def show_rented_cars(self):
            count=0
            for i  in self.rented_cars:
                count+=1
                return print(f'{count}.name:{i.name}, \n year:{i.year}, \n car_number:{i.car_number}, \n price_one_day:{i.price_one_day}')
            print("❌ 🚗 rented_cars Bazamizda Mashina yoq")
        def rentcompany_balance(self):
            print(f"💰💰Balans>> {self.balance} so'm")
rend=RentCompany()

def Rentcompany_manager(s:RentCompany):
    while True:
        kod=input("======RENTCOMPANY-MANAGER====== \n 1.add_car \n 2.show_cars \n 3.update_car \n 4.rend_cars \n 5.show_all_cars \n 6.return_car \n 7.show_rented_cars \n 8.rentcompany_balance \n tanlov(1/2/3/4/5/6/7):")
        if kod=="1":
            s.add_car()
        elif kod=="2":
            print("-------------------------------")
            s.show_cars()
            print("-------------------------------")
        elif kod=="3":
            s.update_car()
        elif kod=="4":
            s.rend_cars()
        elif kod=="5":
            print("-------------------------------")
            s.show_all_cars()
            print("-------------------------------")
        elif kod=="6":
            s.return_car()
        elif kod=="7":
            print("-------------------------------")
            s.show_rented_cars()
            print("-------------------------------")
        elif kod=="8":
            print("-------------------------------")

            s.rentcompany_balance()

            print("-------------------------------")
        else:
            break
Rentcompany_manager(rend)

































