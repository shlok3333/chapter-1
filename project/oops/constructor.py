class emp:
    name="shlok"
    language="python"
    salary=100000

    def __init__(self, name, salary, language):
            print("constructor is called")
            self.name = name
            self.salary = salary
            self.language = language
            print("i am creating an object")

    def getinfo(self):
        print("name is ",self.name," and salary is ",self.salary,"language is ",self.language)

    @staticmethod
    def greet():
        print("hello world")

shlok=emp("shlok",100000,"java")
