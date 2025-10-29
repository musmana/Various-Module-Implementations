students = []

def add_student(name, age, grade):
    students.append({'name': name, 'age': age, 'grade': grade})
    return f"Student {name} added"

def remove_student(name):
    global students
    students = [s for s in students if s['name'] != name]
    return f"Student {name} removed"

def display_students():
    return students