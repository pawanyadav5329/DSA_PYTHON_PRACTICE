
class Stack(list):
    def is_empty(self):
        return len(self)==0
    def push(self,data):
        return self.append(data)
    def pops(self):
        if not self.is_empty():
            return self.pop()
        else:
            raise IndexError("stack is not empty")
    def peek(self):
        if not self.is_empty():
            return self[-1]
        else:
            raise IndexError("stack is not empty")
    def size(self):
        return len(self)

    def insert(self,index,data):
        raise AttributeError("no attribute 'insert' in stack ")

    def display(self):
        if self.is_empty():
            print("stack is empty")
        else:
            print("Stack elements (top to bottom):")
            for i in reversed(self):
                print(i)

s2 = Stack()
s2.push(39)
s2.push(55)
s2.push(57)









