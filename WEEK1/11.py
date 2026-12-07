
class Student:
    def get_details(self):
        self.name = input("Enter Student Name: ")
        self.hall_no = input("Enter Hall Ticket Number: ")

        self.m1 = int(input("Enter Maths Marks: "))
        self.m2 = int(input("Enter Physics Marks: "))
        self.m3 = int(input("Enter Chemistry Marks: "))
        
    def display_result(self):
        total = self.m1 + self.m2 + self.m3

        print("\n----- STUDENT RESULT -----")
        print("Student Name:", self.name)
        print("Hall Ticket Number:", self.hall_no)
        print("Maths:", self.m1)
        print("Physics:", self.m2)
        print("Chemistry:", self.m3)
        print("Total Marks:", total)


s = Student()
s.get_details()
s.display_result()
