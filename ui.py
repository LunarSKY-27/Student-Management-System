import tkinter as tk
from tkinter import messagebox

import student
import file_manager


window = tk.Tk()

window.title("Student Management System")

window.geometry("900x650")

try:
    student.student = file_manager.load_data()

except:
    student.student = {}
   
student_id_label = tk.Label(window, text="Student ID")
name_label = tk.Label(window, text="Name")
course_label = tk.Label(window, text="Course")
semester_label = tk.Label(window, text="Semester")

subject1_label = tk.Label(window, text="Subject 1")
subject2_label = tk.Label(window, text="Subject 2")
subject3_label = tk.Label(window, text="Subject 3")
subject4_label = tk.Label(window, text="Subject 4")
subject5_label = tk.Label(window, text="Subject 5")
subject6_label = tk.Label(window, text="Subject 6")

student_id_entry = tk.Entry(window)

name_entry = tk.Entry(window)

course_entry = tk.Entry(window)

semester_entry = tk.Entry(window)

subject1_entry = tk.Entry(window)
subject2_entry = tk.Entry(window)
subject3_entry = tk.Entry(window)
subject4_entry = tk.Entry(window)
subject5_entry = tk.Entry(window)
subject6_entry = tk.Entry(window)

student_id_label.grid(row=0,column=0,padx=10,pady=5,sticky="w")
student_id_entry.grid(row=0,column=1,padx=10,pady=5)

name_label.grid(row=1,column=0,padx=10,pady=5,sticky="w")
name_entry.grid(row=1,column=1,padx=10,pady=5)

course_label.grid(row=2,column=0,padx=10,pady=5,sticky="w")
course_entry.grid(row=2,column=1,padx=10,pady=5)

semester_label.grid(row=3,column=0,padx=10,pady=5,sticky="w")
semester_entry.grid(row=3,column=1,padx=10,pady=5)

subject1_label.grid(row=4,column=0,padx=10,pady=5,sticky="w")
subject1_entry.grid(row=4,column=1,padx=10,pady=5)

subject2_label.grid(row=5,column=0,padx=10,pady=5,sticky="w")
subject2_entry.grid(row=5,column=1,padx=10,pady=5)

subject3_label.grid(row=6,column=0,padx=10,pady=5,sticky="w")
subject3_entry.grid(row=6,column=1,padx=10,pady=5)

subject4_label.grid(row=7,column=0,padx=10,pady=5,sticky="w")
subject4_entry.grid(row=7,column=1,padx=10,pady=5)

subject5_label.grid(row=8,column=0,padx=10,pady=5,sticky="w")
subject5_entry.grid(row=8,column=1,padx=10,pady=5)

subject6_label.grid(row=9,column=0,padx=10,pady=5,sticky="w")
subject6_entry.grid(row=9,column=1,padx=10,pady=5)

output_box = tk.Text(window,width=55,height=24)

output_box.grid(row=0,column=2,rowspan=20,padx=20)


def add_student_button():

    student_ID = student_id_entry.get().strip()
    name = name_entry.get()
    course = course_entry.get()
    semester = semester_entry.get()

    subject_1 = subject1_entry.get()
    subject_2 = subject2_entry.get()
    subject_3 = subject3_entry.get()
    subject_4 = subject4_entry.get()
    subject_5 = subject5_entry.get()
    subject_6 = subject6_entry.get()

    student.add_student(
        student_ID,
        name,
        course,
        semester,
        subject_1,
        subject_2,
        subject_3,
        subject_4,
        subject_5,
        subject_6
    )

    file_manager.save_data(student.student)

    messagebox.showinfo("Success", "Student Added Successfully!")


def search_student_button():

    student_ID = student_id_entry.get().strip()

    student_data = student.search_student(student_ID)

    if student_data == None:
        messagebox.showerror("Error", "Student Not Found!")
        return

    name_entry.delete(0, tk.END)
    course_entry.delete(0, tk.END)
    semester_entry.delete(0, tk.END)

    subject1_entry.delete(0, tk.END)
    subject2_entry.delete(0, tk.END)
    subject3_entry.delete(0, tk.END)
    subject4_entry.delete(0, tk.END)
    subject5_entry.delete(0, tk.END)
    subject6_entry.delete(0, tk.END)

    name_entry.insert(0, student_data["Name"])
    course_entry.insert(0, student_data["Course"])
    semester_entry.insert(0, student_data["Semester"])

    subject1_entry.insert(0, student_data["Subject"]["subject_1"])
    subject2_entry.insert(0, student_data["Subject"]["subject_2"])
    subject3_entry.insert(0, student_data["Subject"]["subject_3"])
    subject4_entry.insert(0, student_data["Subject"]["subject_4"])
    subject5_entry.insert(0, student_data["Subject"]["subject_5"])
    subject6_entry.insert(0, student_data["Subject"]["subject_6"])

    update_button.grid()
    delete_button.grid()

    messagebox.showinfo("Success", "Student Found!")
    
    
def update_student_button():

    student_ID = student_id_entry.get().strip()

    new_name = name_entry.get()
    new_course = course_entry.get()
    new_semester = semester_entry.get()

    new_subject_1 = subject1_entry.get()
    new_subject_2 = subject2_entry.get()
    new_subject_3 = subject3_entry.get()
    new_subject_4 = subject4_entry.get()
    new_subject_5 = subject5_entry.get()
    new_subject_6 = subject6_entry.get()

    success = student.update_student(
        student_ID,
        new_name,
        new_course,
        new_semester,
        new_subject_1,
        new_subject_2,
        new_subject_3,
        new_subject_4,
        new_subject_5,
        new_subject_6
    )

    if success:

        file_manager.save_data(student.student)

        messagebox.showinfo(
            "Success",
            "Student Updated Successfully!"
        )

    else:

        messagebox.showerror(
            "Error",
            "Student Not Found!"
        )


def delete_student_button():

    student_ID = student_id_entry.get().strip()

    student.delete_student(student_ID)

    file_manager.save_data(student.student)

    messagebox.showinfo(
        "Success",
        "Student Deleted Successfully!"
    )

    student_id_entry.delete(0, tk.END)
    name_entry.delete(0, tk.END)
    course_entry.delete(0, tk.END)
    semester_entry.delete(0, tk.END)

    subject1_entry.delete(0, tk.END)
    subject2_entry.delete(0, tk.END)
    subject3_entry.delete(0, tk.END)
    subject4_entry.delete(0, tk.END)
    subject5_entry.delete(0, tk.END)
    subject6_entry.delete(0, tk.END)

    update_button.grid_remove()
    delete_button.grid_remove()


def show_all_students_button():

    output_box.delete("1.0", tk.END)

    for student_ID, details in student.student.items():

        output_box.insert(tk.END, f"ID : {student_ID}\n")
        output_box.insert(tk.END, f"Name : {details['Name']}\n")
        output_box.insert(tk.END, f"Course : {details['Course']}\n")
        output_box.insert(tk.END, f"Semester : {details['Semester']}\n")

        output_box.insert(tk.END, "Subjects\n")

        for subject, value in details["Subject"].items():
            output_box.insert(tk.END, f"{subject} : {value}\n")

        output_box.insert(tk.END, "\n-------------------------\n\n")


add_button = tk.Button(
    window,
    text="Add Student",
    command=add_student_button
)

add_button.grid(row=10, column=0, columnspan=2, pady=10)


search_button = tk.Button(
    window,
    text="Search Student",
    command=search_student_button
)

search_button.grid(row=11, column=0, columnspan=2, pady=5)

update_button = tk.Button(
    window,
    text="Update Student",
    command=update_student_button
)

delete_button = tk.Button(
    window,
    text="Delete Student",
    command=delete_student_button
)

show_all_button = tk.Button(
    window,
    text="Show All Students",
    command=show_all_students_button
)

show_all_button.grid(row=14, column=0, columnspan=2, pady=5)

update_button.grid(row=12, column=0, columnspan=2, pady=5)
delete_button.grid(row=13, column=0, columnspan=2, pady=5)

update_button.grid_remove()
delete_button.grid_remove()


window.mainloop()