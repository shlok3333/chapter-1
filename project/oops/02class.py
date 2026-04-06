class emp:
    name="shlok"
    language="python"
    salary=100000
    def getinfo(self):
        print("name is ",self.name," and salary is ",self.salary,"language is ",self.language)

shlok=emp()
shlok.language="java"
shlok.getinfo()