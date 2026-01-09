class student2:
  
  def __init__(self, name, grade):
        self.name = name
        self.grade = grade

  def details(self):
            print("My name is", self.name)
            print("I am in grade", self.grade)

ob = student2("Penguin", 10)
ob.details()

