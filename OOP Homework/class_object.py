class Student_profile():
    def __init__(self):
        self.first_name = "John"
        self.middle_name = "Nicholas"
        self.last_name = "Pork"
        self.DoB = "29/2/2016"
        self.height = "167cm"
        self.weight = "69kg"
        self.current_school = "Streamer University"
        self.GPA = "6.7"



    def profile_creator(self):
        print(f"Student: {self.first_name} {self.middle_name} {self.last_name}")
        print(f" Date of Birth: {self.DoB}")
        print(f" height: {self.height}, weight: {self.weight}")
        print(f"currently attends {self.current_school} GPA {self.GPA}")

p1 = Student_profile()
p1.profile_creator()
