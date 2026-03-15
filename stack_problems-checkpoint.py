class stack:
    def __init__(self):
        self.l=[]
    def is_empty(self):
        return self.l==0
    def push(self,data):
        return self.l.append(data)
    def pop(self):
        if not self.is_empty():
            return self.l.pop()
        else:
            raise IndexError("stack is empty")
    def peek(self):
        if not self.is_empty():
            return self.l[-1]
        else:
            raise IndexError("stack is empty")
    def size(self):
        return len(self.l) 

s1=stack()
s1.push(10)
s1.push(20)
s1.push(30)           
s1.push(40)           
s1.push(50)  
print(s1.push(20))       

