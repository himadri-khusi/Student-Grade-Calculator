import tkinter as tk
from tkinter import messagebox

# Main Window
root = tk.Tk()
root.title("Student Grade Calculator")
root.geometry("550x650")
root.configure(bg="#EAF0F6")

# Store Subject Marks
subjects = []

# Heading
title = tk.Label(
    root,
    text="Student Grade Calculator",
    font=("Arial", 21, "bold"),
    bg="#EAF0F6"
)
title.pack(pady=20)

# Student Name
tk.Label(
    root,
    text="Student Name:",
    font=("Arial", 12),
    bg="#EAF0F6"
).pack()

name_entry = tk.Entry(root, font=("Arial", 12), width=30)
name_entry.pack(pady=8)

# Subject Name
tk.Label(
    root,
    text="Subject Name:",
    font=("Arial", 12),
    bg="#EAF0F6"
).pack()

subject_entry = tk.Entry(root, font=("Arial", 12), width=30)
subject_entry.pack(pady=8)

# Marks Input
tk.Label(
    root,
    text="Enter Marks (Out of 100):",
    font=("Arial", 12),
    bg="#EAF0F6"
).pack()

marks_entry = tk.Entry(root, font=("Arial", 12), width=30)
marks_entry.pack(pady=8)

# Subject List
subject_list = tk.Listbox(
    root,
    width=40,
    height=6,
    font=("Arial", 11)
)
subject_list.pack(pady=15)


# Add Subject Function
def add_subject():

    subject = subject_entry.get().strip()
    marks = marks_entry.get().strip()

    if not subject or not marks:
        messagebox.showerror("Error", "Please enter all details.")
        return

    try:
        marks = float(marks)
    except ValueError:
        messagebox.showerror("Error", "Marks must be numeric.")
        return

    if marks < 0 or marks > 100:
        messagebox.showerror("Error", "Marks must be between 0 and 100.")
        return

    subjects.append((subject, marks))

    subject_list.insert(
        tk.END,
        subject + " - " + str(marks)
    )

    subject_entry.delete(0, tk.END)
    marks_entry.delete(0, tk.END)


# Calculate Grade
def calculate_grade(percentage):

    if percentage >= 90:
        return "A+ (Outstanding)"

    elif percentage >= 80:
        return "A (Excellent)"

    elif percentage >= 70:
        return "B (Good)"

    elif percentage >= 60:
        return "C (Average)"

    elif percentage >= 40:
        return "D (Pass)"

    else:
        return "F (Fail)"


# Calculate Result
def calculate_result():

    if not subjects:
        messagebox.showerror("Error", "Add at least one subject.")
        return

    name = name_entry.get().strip()

    if not name:
        name = "Student"

    total = sum(marks for subject, marks in subjects)
    maximum = len(subjects) * 100

    percentage = (total / maximum) * 100

    grade = calculate_grade(percentage)

    result_box.delete("1.0", tk.END)

    result_box.insert(tk.END, "STUDENT RESULT REPORT\n")
    result_box.insert(tk.END, "------------------------------\n")

    result_box.insert(tk.END, f"Student Name: {name}\n\n")

    for subject, marks in subjects:
        result_box.insert(
            tk.END,
            f"{subject}: {marks}/100\n"
        )

    result_box.insert(tk.END, "\n------------------------------\n")

    result_box.insert(
        tk.END,
        f"Total Marks: {total}/{maximum}\n"
    )

    result_box.insert(
        tk.END,
        f"Percentage: {percentage:.2f}%\n"
    )

    result_box.insert(
        tk.END,
        f"Final Grade: {grade}\n"
    )


# Add Subject Button
add_button = tk.Button(
    root,
    text="Add Subject",
    command=add_subject,
    font=("Arial", 11, "bold"),
    width=20
)
add_button.pack(pady=5)

# Calculate Button
calculate_button = tk.Button(
    root,
    text="Calculate Result",
    command=calculate_result,
    font=("Arial", 11, "bold"),
    bg="#B8D8F0",
    width=20
)
calculate_button.pack(pady=5)

# Result Display
result_box = tk.Text(
    root,
    width=55,
    height=10,
    font=("Arial", 10)
)
result_box.pack(pady=15)

# Run Application
root.mainloop()