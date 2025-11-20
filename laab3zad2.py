class Student:
    def __init__(self, name, age, student_id):

        self.name = name
        self.age = age
        self.student_id = student_id

    def display_info(self):

        print(f"Имя: {self.name}")
        print(f"Возраст: {self.age}")
        print(f"Номер зачетки: {self.student_id}")

student1 = Student("Илья Петров", 20, "221390")
student2 = Student("Мария Сидорова", 19, "221390")

student1.display_info()
print("----------------------")
student2.display_info()