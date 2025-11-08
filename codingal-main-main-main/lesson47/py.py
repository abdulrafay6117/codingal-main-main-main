class person:
    def __init__(self, name, age, city):
        self.name = name
        self.age = age
        self.city = city

    def introduce(self):
        print(f"Hi I am a person.")

class Student(person):
    def __init__(self, name, age, city, student_id):
        super().__init__(name, age, city)
        self.student_id = student_id

    def introduce(self):
        print(f"Hi, I am {self.name}, a student from {self.city}, and my student ID is {self.student_id}.")

p1 = person("Alice", 30, "lahore")
p1.introduce()

s1 = Student("talha", 20, "karachi", "804")
s1.introduce()