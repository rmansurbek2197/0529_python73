class HomeworkScheduler:
    def __init__(self):
        selfhomeworks = []

    def add_homework(self, subject, date, task):
        self.homeworks.append({'subject': subject, 'date': date, 'task': task})

    def delete_homework(self, index):
        try:
            del self.homeworks[index]
        except IndexError:
            print("Index not found")

    def view_all_homework(self):
        for i, homework in enumerate(self.homeworks):
            print(f"{i+1}. {homework['subject']} - {homework['date']} - {homework['task']}")

    def search_homework(self, subject):
        results = [homework for homework in self.homeworks if homework['subject'] == subject]
        for i, homework in enumerate(results):
            print(f"{i+1}. {homework['subject']} - {homework['date']} - {homework['task']}")

class Student:
    def __init__(self, name):
        self.name = name
        self.scheduler = HomeworkScheduler()

    def add_homework(self, subject, date, task):
        self.scheduler.add_homework(subject, date, task)

    def delete_homework(self, index):
        self.scheduler.delete_homework(index)

    def view_all_homework(self):
        self.scheduler.view_all_homework()

    def search_homework(self, subject):
        self.scheduler.search_homework(subject)

def main():
    students = []
    while True:
        print("1. Create student")
        print("2. Add homework")
        print("3. Delete homework")
        print("4. View all homework")
        print("5. Search homework")
        print("6. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            name = input("Enter student name: ")
            students.append(Student(name))
            print("Student created successfully")
        elif choice == "2":
            if not students:
                print("No students available")
                continue
            for i, student in enumerate(students):
                print(f"{i+1}. {student.name}")
            student_index = int(input("Choose a student: ")) - 1
            subject = input("Enter subject: ")
            date = input("Enter date: ")
            task = input("Enter task: ")
            students[student_index].add_homework(subject, date, task)
            print("Homework added successfully")
        elif choice == "3":
            if not students:
                print("No students available")
                continue
            for i, student in enumerate(students):
                print(f"{i+1}. {student.name}")
            student_index = int(input("Choose a student: ")) - 1
            students[student_index].view_all_homework()
            homework_index = int(input("Choose a homework to delete: ")) - 1
            students[student_index].delete_homework(homework_index)
            print("Homework deleted successfully")
        elif choice == "4":
            if not students:
                print("No students available")
                continue
            for i, student in enumerate(students):
                print(f"{i+1}. {student.name}")
            student_index = int(input("Choose a student: ")) - 1
            students[student_index].view_all_homework()
        elif choice == "5":
            if not students:
                print("No students available")
                continue
            for i, student in enumerate(students):
                print(f"{i+1}. {student.name}")
            student_index = int(input("Choose a student: ")) - 1
            subject = input("Enter subject: ")
            students[student_index].search_homework(subject)
        elif choice == "6":
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()