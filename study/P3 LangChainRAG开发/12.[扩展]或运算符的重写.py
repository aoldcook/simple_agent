class Test():
    def __init__(self,name) -> None:
        self.name=name

    def __or__(self, other):
        return Mysequence(self,other)
    
    def __str__(self):
        return self.name

class Mysequence():
    def __init__(self,*args) -> None:
        self.sequence=[]
        for i in args:
            self.sequence.append(i)
    
    def __or__(self,other):
        self.sequence.append(other)
        return self

    def run(self):
        for i in self.sequence:
            print(i)

            
if __name__=="__main__":
    a=Test("a")
    b=Test("b")
    c=Test("c")
    d=a|b|c
    d.run()
    print(type(d))
