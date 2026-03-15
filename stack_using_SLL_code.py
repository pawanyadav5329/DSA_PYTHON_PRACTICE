from singly_linked_list_problems import *
class Stack:
    def __init__(self):
        self.mylist=SLL()
        self.item_count=0
    def is_empty(self):
        return self.mylist.is_empty()
    def push(self,data):
        self.item_count+=1
        return self.mylist.insert_at_start(data)
    def pop(self):
        if not self.is_empty():
            self.item_count-=1
            return self.mylist.delete_first()
        else:
            raise IndexError("stack is empty")
    def peek(self):
        if not self.is_empty():
            return self.mylist.start.item
    def size(self):
        return self.item_count

    def Display(self):
        return self.item_count
s=Stack()
s.push(23)
s.push(44)
s.push(67)
s.push(32)
s.push(11)
# print("top element in stack is :",s.peek())
# s.pop()
# print("top element in stack is :",s.peek())
# print("total element in stack is :",s.size())
# s.pop()
# print("total element in stack is :",s.size())
s.Display()











