import json

def save_data(student_data):
	
	with open("student_data.json", "w") as file:
		json.dump(student_data, file)

def load_data():
	
	with open("student_data.json", "r") as file:
		student_data = json.load(file)
		
		return student_data