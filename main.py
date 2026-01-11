import json
import os
import re
from tabulate import tabulate
from datetime import datetime

DATA_FILE = 'students.json'


def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return []


def save_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=4)


def validate_id(data, student_id):
    if not student_id.isdigit():
        return False, "ID must be a number."
    student_id = int(student_id)
    if any(s['id'] == student_id for s in data):
        return False, "ID already exists."
    return True, student_id


def validate_name(name):
    if not name.strip():
        return False, "Name cannot be empty."
    return True, name.strip()


def validate_date_of_birth(dob):
    try:
        datetime.strptime(dob, '%Y-%m-%d')
        return True, dob
    except ValueError:
        return False, "Date of birth must be in YYYY-MM-DD format."


def validate_contact_no(contact):
    if not re.match(r'^\d{10}$', contact):
        return False, "Contact number must be exactly 10 digits."
    return True, contact


def validate_email_id(email):
    if not re.match(r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$', email):
        return False, "Invalid email format."
    return True, email


def add_student(data):
    print("\nAdd Student:")
    while True:
        student_id = input("Enter ID: ")
        valid, result = validate_id(data, student_id)
        if not valid:
            print(f"Error: {result}")
            continue
        student_id = result
        break

    while True:
        name = input("Enter Name: ")
        valid, result = validate_name(name)
        if not valid:
            print(f"Error: {result}")
            continue
        name = result
        break

    while True:
        dob = input("Enter Date of Birth (YYYY-MM-DD): ")
        valid, result = validate_date_of_birth(dob)
        if not valid:
            print(f"Error: {result}")
            continue
        dob = result
        break

    while True:
        contact = input("Enter Contact Number: ")
        valid, result = validate_contact_no(contact)
        if not valid:
            print(f"Error: {result}")
            continue
        contact = result
        break

    while True:
        email = input("Enter Email ID: ")
        valid, result = validate_email_id(email)
        if not valid:
            print(f"Error: {result}")
            continue
        email = result
        break

    data.append({'id': student_id, 'name': name, 'date_of_birth': dob, 'contact_no': contact, 'email_id': email})
    save_data(data)
    print("Student added successfully.")


def view_students(data):
    if not data:
        print("No students found.")
        return
    headers = ['ID', 'Name', 'Date of Birth', 'Contact No.', 'Email ID']
    table = [[s['id'], s['name'], s['date_of_birth'], s['contact_no'], s['email_id']] for s in data]
    print("\nStudent Records:")
    print(tabulate(table, headers=headers, tablefmt='grid'))


def update_student(data):
    if not data:
        print("No students to update.")
        return
    view_students(data)
    student_id = input("Enter ID of student to update: ")
    if not student_id.isdigit():
        print("Invalid ID.")
        return
    student_id = int(student_id)
    student = next((s for s in data if s['id'] == student_id), None)
    if not student:
        print("Student not found.")
        return

    print(f"Updating {student['name']}:")
    name = input(f"Name ({student['name']}): ").strip() or student['name']
    valid, name = validate_name(name)
    if not valid:
        print(f"Error: {name}")
        return

    dob = input(f"Date of Birth ({student['date_of_birth']}): ").strip() or student['date_of_birth']
    valid, dob = validate_date_of_birth(dob)
    if not valid:
        print(f"Error: {dob}")
        return

    contact = input(f"Contact No. ({student['contact_no']}): ").strip() or student['contact_no']
    valid, contact = validate_contact_no(contact)
    if not valid:
        print(f"Error: {contact}")
        return

    email = input(f"Email ID ({student['email_id']}): ").strip() or student['email_id']
    valid, email = validate_email_id(email)
    if not valid:
        print(f"Error: {email}")
        return

    student.update({'name': name, 'date_of_birth': dob, 'contact_no': contact, 'email_id': email})
    save_data(data)
    print("Student updated successfully.")


def delete_student(data):
    if not data:
        print("No students to delete.")
        return
    view_students(data)
    student_id = input("Enter ID of student to delete: ")
    if not student_id.isdigit():
        print("Invalid ID.")
        return
    student_id = int(student_id)
    student = next((s for s in data if s['id'] == student_id), None)
    if not student:
        print("Student not found.")
        return
    confirm = input(f"Are you sure you want to delete {student['name']}? (y/n): ").lower()
    if confirm == 'y':
        data.remove(student)
        save_data(data)
        print("Student deleted successfully.")
    else:
        print("Deletion cancelled.")


def main():
    data = load_data()
    while True:
        print("\nStudent Record Manager")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")
        choice = input("Choose an option: ").strip()

        if choice == '1':
            add_student(data)
        elif choice == '2':
            view_students(data)
        elif choice == '3':
            update_student(data)
        elif choice == '4':
            delete_student(data)
        elif choice == '5':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()