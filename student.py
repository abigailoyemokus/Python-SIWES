class Student:
    def __init__(self, name, matric_number, department, scores):
        self.name = name
        self.matric_number = matric_number
        self.department = department
        self.__scores = scores

    def calculate_average(self):
        return sum(self.__scores) / len(self.__scores)

    def display_profile(self):
        print("\n--- STUDENT PROFILE ---")
        print("Name:", self.name)
        print("Matric Number:", self.matric_number)
        print("Department:", self.department)
        print("Average Score:", self.calculate_average())


student1 = Student("Mike", "FOC/19/20/800000", "Computer Science", [80, 75, 90, 85])

student1.display_profile()