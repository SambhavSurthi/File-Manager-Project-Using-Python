from pathlib import Path
import os


def create():
    try:
        path = Path("Testing-Environment")
        print("-------Files In The Environment--------")
        files = [file for file in path.iterdir() if file.is_file()]
        for i in files:
            print(i)

        folders = [folder for folder in path.iterdir() if folder.is_dir()]
        for i in folders:
            print(i)
        print("---------------------------------------")
        ip=input("Enter Your File Name with its extension: ")
        ida=input("Enter the Data You Want to write in the file: ")
        # f=open("./Testing-Environment/"+ip,"w")
        with open("./Testing-Environment/"+ip,"w") as f:
            f.write(ida)
        print(f"Successfully Created {f}")
    except Exception as exp:
        print(f'Build Unsuccessfull with exception {exp}')


def read():
    try:
        path = Path("Testing-Environment")
        print("-------Files In The Environment--------")
        files = [file for file in path.iterdir() if file.is_file()]
        for i in files:
            print(i)
        print("---------------------------------------")

        f = input("Enter the file you want to read with extension: ")
        print("---------------Start Of The File-------------------")
        fr = open('./Testing-Environment/' + f)
        print(fr.read())

        print("---------------End Of The File-------------------")

    except Exception as exp:
        print(f"File Reading Unsuccessful ")


def update():
    try:
        path = Path("Testing-Environment")
        print("-------Files In The Environment--------")
        files = [file for file in path.iterdir() if file.is_file()]
        for i in files:
            print(i)
        print("---------------------------------------")

        print("1) Add Data In the File")
        print("2) Overwrite Existing Data In the ")

        choice=int(input("Enter your choice: "))

        if choice==1:
            ifile=input("Enter the file you want to update with extension: ")
            idata=input("Enter the data you want to add: ")

            with open('./Testing-Environment/' + ifile,"a") as f:
                f.write(idata)

            print("------------File Write Successfull------------")


        if choice==2:
            f = input("Enter the file you want to update with extension: ")
            fdata = input("Enter the data you want to add: ")

            with open('./Testing-Environment/'+f , "w") as f:
                f.write(fdata)
            print("------------File Write Successfull------------")

    except Exception as exp:
        print(f"Update Unsuccessful Due to {exp}")



def delete():
    try:
        path = Path("Testing-Environment")
        print("-------Files In The Environment--------")
        files = [file for file in path.iterdir() if file.is_file()]
        for i in files:
            print(i)
        print("---------------------------------------")

        f=input("Enter the File You Want to Delete: ")

        os.remove('./Testing-Environment/'+f)
        print("Deletion Successful")

    except Exception as exp:
        print(f"Deletion Unsuccessful due to {exp}")


def deleteAll():
    try:
        path = Path("Testing-Environment")
        print("-------Files In The Environment--------")
        files = [file for file in path.iterdir() if file.is_file()]
        for i in files:
            print(i)
        print("---------------------------------------")
        for i in files:
            os.remove(i)
        print("All Files Deletion Successful")

    except Exception as exp:
        print(f"Deletion Unsuccessful due to {exp}")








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