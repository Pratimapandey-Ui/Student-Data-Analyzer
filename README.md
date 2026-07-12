# 🎓 Student Data Analyser

A command-line based Student Management System built in Python.

This project allows users to add, search, edit, delete, and analyze student records stored in a CSV file. It is built using Object-Oriented Programming (OOP), file handling, exception handling, and modular programming.

---

##  Features

-  Add a new student
-  Search a student by Roll Number
-  Edit student details
-  Delete a student
-  Calculate a student's average marks
-  Calculate a student's grade
-  Find the class topper
-  Store data permanently using CSV files
-  Input validation and exception handling

---

##  Technologies Used

- Python 3
- Object-Oriented Programming (Classes & Objects)
- CSV File Handling
- Exception Handling
- Functions
- Modular Programming

---

##  Project Structure

```
StudentDataAnalyser/
│
├── main.py                  # Main menu and program logic
├── studentdataAnalyser.py   # Student class
├── data.csv                 # Stores student records
├── README.md
```

---

##  CSV Format

Student records are stored in the following format:

```
Roll,Name,Mathematics,Physics,Chemistry
```

Example:

```
101,Rahul,90,85,88
102,Anita,95,92,90
103,Rohan,78,81,84
```

---

##  How to Run

1. Clone the repository

```bash
git clone https://github.com/Pratimapandey-Ui/StudentDataAnalyser.git
```

2. Open the project folder

```bash
cd StudentDataAnalyser
```

3. Run the program

```bash
python main.py
```

---

##  Sample Output

```
===================== Student Data Analyser =====================

1. Add Student
2. Delete Student
3. Search Student
4. Edit Student
5. Grade Calculation
6. Average Calculation
7. Check Topper
8. Exit

Enter choice: 1

Enter Roll Number: 101
Enter Name: Rahul
Enter Mathematics Marks: 90
Enter Physics Marks: 85
Enter Chemistry Marks: 88

Student added successfully.
```

---

##  Concepts Practiced

This project helped me practice:

- Classes & Objects
- Constructors (`__init__`)
- Instance Methods
- Helper Functions
- File Handling
- Reading & Writing CSV Files
- Searching Records
- Updating Records
- Deleting Records
- Exception Handling (`try-except`)
- Input Validation
- Code Reusability
- Modular Programming

---

##  Future Improvements

- Search students by name
- Sort students by average marks
- Display complete student list
- Export reports
- Add subject-wise statistics
- Support JSON storage
- Unit testing

---

##  Author

**Pratima Pandey**

GitHub: https://github.com/Pratimapandey-Ui

---

## ⭐ Acknowledgements

This project was built as part of my Python learning journey to strengthen my programming fundamentals before moving into Artificial Intelligence and Machine Learning.