class Student_profile():
    def __init__(self,f_name,m_name,l_name,DoB, height, weight, current_school,GPA):
        self.first_name = f_name
        self.middle_name = m_name
        self.last_name = l_name
        self.DoB = DoB
        self.height = height
        self.weight = weight
        self.current_school = current_school
        self.GPA = GPA



    def profile_creator(self):
        print(f"Student: {self.first_name} {self.middle_name} {self.last_name}")
        print(f" Date of Birth: {self.DoB}")
        print(f" height: {self.height}, weight: {self.weight}")
        print(f"currently attends {self.current_school} GPA {self.GPA}")

student1 = Student_profile("Bob","Billy","Bindles", "23/4/2010","7-foot-10","200lbs","Aarkvard Tech","3.0")
student1.profile_creator()

#creating a new object

student2 = Student_profile("Jonas","Macabee","Mallouward","14/8/2006","6-foot-7","180lbs", "Storkford Prep", "3.2")
student2.profile_creator()

#accesing properties from the objects - object_name.property_name

print(student1.DoB)
print(student2.last_name,student2.height)

#editing/changing/modifiying property values
student1.GPA = "34552425425.5"
student1.profile_creator()
student2.weight = " 100lbs"
student2.profile_creator()
