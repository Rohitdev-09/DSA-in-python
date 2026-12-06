class student :
    college = "ST ANDREW'S INSTITUTE OF TECHNOLOGY AND MANAGEMENT"

    @classmethod
    def change_college(cls, name) :
        cls.college = name

    @staticmethod
    def marks(phy, math) :
        return phy+math
    
    def __init__(self, name, roll, sec):
        self.name = name
        self.roll = roll
        self.sec = sec

    def display(self) :
        print(f"Name : {self.name}")
        print(f"Roll.no : {self.roll}")
        print(f"Sec : {self.sec}")
        print(f"College Name : {self.college}")


s = student("Rohit", 253117, "A")    #object
student.change_college("WORLD COLLEGE")
s.display()
print(f"Marks : {s.marks(25, 30)}")