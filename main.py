from studentdataAnalyser import Student


def create_student(parts):
    return Student(
        int(parts[0]),
        parts[1],
        int(parts[2]),
        int(parts[3]),
        int(parts[4])
    )

def add_student():
    try:
        roll = int(input("Enter Roll Number: "))
    except ValueError:
        print("Enter valid input")
        return
    try:
        with open("data.csv", "r") as f:
            for line in f:
                parts = line.strip().split(",")
                if int(parts[0]) == roll:
                    print("Roll number already exists.")
                    return
    except FileNotFoundError:
        pass
    name= input("Enter Your Name: ")
    try:
        mathematics= int(input("Enter Your Marks in mathemetics: "))
    except ValueError:
                print("Enter valid input")
                return    
    try:
        physics= int(input("Enter Your Marks in physics: "))
    except ValueError:
                print("Enter valid input")
                return    
    try:
            chemistry= int(input("Enter Your Marks in chemistry: "))
    except ValueError:
                print("Enter valid input")  
                return  


    student = Student(
        roll,
        name,
        mathematics,
        physics,
        chemistry
        )  
    
    with open("data.csv","a") as f:
        f.write(f"{roll},{name},{mathematics},{physics},{chemistry}\n")
    
    return student
    


def delete_student():
    try:
        rollNo = int(input("Enter Roll Number: "))
    except ValueError:
        print("Enter valid input") 
        return   
    deletion=False
    with open("data.csv","r") as f:
        lines=f.readlines()

    with open("data.csv","w") as f:    
        for line in lines:
            parts=line.strip().split(",")
            if int(parts[0])==rollNo:
                deletion=True
                continue
            f.write(line)

        if deletion:
            print("student deleted successfully")
        else:
            print("file not found")


def edit_student():
    try:
        rollNo = int(input("Enter Roll Number: "))
    except ValueError:
        print("Enter valid input")
        return    
    print("0.edit roll no.")
    print("1.edit Name")
    print("2.edit mathematics")
    print("3.edit physics")
    print("4.edit chemistry")

    try:
        choice = int(input("Enter choice: "))
    except ValueError:
        print("Invalid input")
        return
    
    if choice not in range(5):
        print("Invalid choice.")
        return
    if choice==1:
            editedvalue=input("enter the correct detail: ")
    else:
        try:
            editedvalue=int(input("enter the correct detail: "))
        except ValueError:
            print("ENTER VALID VALUE")  
            return  
    edited=False
    with open("data.csv","r") as f:
        lines=f.readlines()

    with open("data.csv","w") as f:    
        for line in lines:
            parts=line.strip().split(",")
            if int(parts[0])==rollNo:
                parts[choice]=str(editedvalue)
                edited=True
            f.write(",".join(parts) + "\n")

        if edited:
            print("student edited successfully")
        else:
            print("file not found")
    

def search_student():
    try:
        rollNo = int(input("Enter Roll Number: "))
    except ValueError:
        print("Enter valid input")
        return    
    found = False

    with open("data.csv", "r") as f:
        for line in f:
            parts = line.strip().split(",")
            
            if int(parts[0]) == rollNo:
                student = create_student(parts)

                print(f"Roll No      : {student.roll}")
                print(f"Name         : {student.name}")
                print(f"Mathematics  : {student.mathematics}")
                print(f"Physics      : {student.physics}")
                print(f"Chemistry    : {student.chemistry}")
                found = True
                break

    if not found:
        print("Student not found.")


def grade_calculation():
    try:
        rollNo = int(input("Enter Roll Number: "))
    except ValueError:
        print("Enter valid input") 
        return   

    found = False

    with open("data.csv", "r") as f:
        for line in f:
            parts = line.strip().split(",")

            if int(parts[0]) == rollNo:

                student = create_student(parts)

                print(f"Name : {student.name}")
                print(f"Grade : {student.grade()}")

                found = True
                break

    if not found:
        print("Student not found.")


def average_calculation():
    try:
        rollNo = int(input("Enter Roll Number: "))
    except ValueError:
        print("Enter valid input") 
        return   
    found = False

    with open("data.csv", "r") as f:
        for line in f:
            parts = line.strip().split(",")

            if int(parts[0]) == rollNo:

                student = create_student(parts)

                print(f"Name    : {student.name}")
                print(f"Average : {student.average():.2f}")

                found = True
                break

    if not found:
        print("Student not found.")


def check_topper():
    max_average = -1
    topper = None

    with open("data.csv", "r") as f:
        for line in f:
            parts = line.strip().split(",")

            student = create_student(parts)

            avg = student.average()

            if avg > max_average:
                max_average = avg
                topper = student

    if topper:
        print("Topper:", topper.name)
        print(f"Average: {topper.average():.2f}")
    else:
        print("No students found.")


def exit_program():
    print("Thank you for visiting student data Analyser")


def main():
    while True:
        print("\n =====================StudentDataAnalyser=================== ")
        print("1.Add Student")
        print("2.Delete Student")
        print("3.Search Student")
        print("4.Edit Student")
        print("5.Grade Calculation")
        print("6.Average Calculation")
        print("7.Check Topper")
        print("8.Exit")

          
        try:
            choice = int(input("Enter choice: "))
        except ValueError:
            print("Invalid input")
            return
        if choice == 1:
            add_student()   
          
        elif choice == 2:
            delete_student()   
          
        elif choice== 3:
            search_student()   
          
        elif choice== 4:
            edit_student()
          
        elif choice== 5:
            grade_calculation()   
          
        elif choice== 6:
            average_calculation()

        elif choice== 7:
            check_topper()   
          
        elif choice== 8:
            exit_program() 
            break
        else:
            print("Enter a valid choice")  
          

if __name__ =="__main__":
    main()

    