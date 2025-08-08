from pathlib import Path
import os

directory=r"C:\Users\sambhav_surthi\PycharmProjects\PythonProject\Testing-Environment"

def create():
    directory = r"C:\Users\sambhav_surthi\PycharmProjects\PythonProject\Testing-Environment"
    for name in os.listdir(directory):

        if os.path.isdir(os.path.join(directory,name)):
            print(f"->{name}")
        else:
            print(f"file-> {name}")




def read():
    pass

def update():
    pass

def delete():
    pass

def deleteAll():
    pass


while(True):
    print("-----------------Options--------------")
    print("1.Creating")
    print("2.Read")
    print("3.Update")
    print("4.Delete")
    print("5.Delete All")
    print("0.Quit")

    check = int(input("Enter Your Choice: "))

    if check==0:
        break

    if check == 1:
        create()

    if check == 2:
        read()

    if check==3:
        update()

    if check==4:
        delete()

    if check==5:
        deleteAll()




print("-------------Quit Successful---------------")