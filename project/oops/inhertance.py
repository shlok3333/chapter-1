class employee:
    company="google"
    def show(self):
        print(f"employee is created {self.company}")


class coder:
    language = "python"
    def printlanguage(self):
        print(f"coder is created {self.language}")        

class programmer(employee,coder):        
    company="microsoft"
    def showlanguage(self):
        print(f"the company is {self.company} and language {self.language} ")

p=programmer()        
p.showlanguage()