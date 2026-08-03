student = {}

def print_all_student():
	
	for student_id_key, student_details in student.items():		
		
			print(f"{student_id_key} \n")
		
			for information, details in student_details.items():
			
				if information == "Subject":
					print("Subjects \n")
					for subject_information, subject_details in details.items():
						print(f"{subject_information} : {subject_details} \n")
				else:
					print(f"{information} : {details} \n")


def add_student(student_ID, name, course, semester, subject_1, subject_2, subject_3, subject_4, subject_5, subject_6):
	
	if student_ID in student:
		print("Student already exists!")
		
	else:
	
		student[student_ID] = {
			"Name" : name,
			"Course" : course,
			"Semester" : semester,
			"Subject" : {
				"subject_1" : subject_1,
				"subject_2" : subject_2,
				"subject_3" : subject_3,
				"subject_4" : subject_4,
				"subject_5" : subject_5,
				"subject_6" : subject_6
			}
		}


def delete_student(student_ID):
	
	found = False
		
	if student_ID in student:
		print("deleted! \n")
			
		student.pop(student_ID, None)
			
		found = True
	
	if not found:
		print(f"this student ID : {student_ID} not found! \n")



def update_student(student_ID, new_name, new_course, new_semester, new_subject_1, new_subject_2, new_subject_3, new_subject_4, new_subject_5, new_subject_6):

	if student_ID in student:
					
		student[student_ID] ["Name"] = new_name
		student[student_ID] ["Course"] = new_course
		student[student_ID] ["Semester"] = new_semester
		student[student_ID] ["Subject"] ["subject_1"] = new_subject_1
		student[student_ID] ["Subject"] ["subject_2"] = new_subject_2
		student[student_ID] ["Subject"] ["subject_3"] = new_subject_3
		student[student_ID] ["Subject"] ["subject_4"] = new_subject_4
		student[student_ID] ["Subject"] ["subject_5"] = new_subject_5
		student[student_ID] ["Subject"] ["subject_6"] = new_subject_6
		
		return True
						
						
	return False 


def print_one_student(student_ID):
	
	
	
	print(f"{student_ID} \n")
	
	for information, details in student[student_ID].items():
			
				if information == "Subject":
					print("Subjects \n")
					for subject_information, subject_details in details.items():
						print(f"{subject_information} : {subject_details} \n")
				else:
					print(f"{information} : {details} \n") 
		

def search_student(student_ID):

    print("Searching for:", student_ID)
    print("Current dictionary:", student)

    if student_ID in student:
        print("FOUND!")
        return student[student_ID]

    print("NOT FOUND!")
    return None