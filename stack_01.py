class Stack:
    def __init__(self):
        self.item = []
    def is_empty(self):
        return len(self.item)==0
    def push(self,data):
        return self.item.append(data)
    def pop(self):
        if not self.is_empty():
            return self.item.pop()
        else:
            raise IndexError("stack is empty")


    def peek(self):
        if not self.is_empty():
            return self.item[-1]
        else:
            raise IndexError("stack is empty")
    def size(self):
        return len(self.item)

    def display(self):
        if self.is_empty():
            print("stack is empty")
        else:
            print("Stack elements (top to bottom):")
            for i in reversed(self.item):
                print(i)
s1 = Stack()
s1.push(20)
s1.push(30)
s1.push(40)
s1.push(50)
s1.pop()
s1.pop()
s1.push(34)
s1.push(11)
s1.push(55)
s1.peek()
s1.display()




