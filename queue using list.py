class Queue:
    def __init__(self):
        self.items=[]
    def is_empty(self):
        return len(self.items)==0
    def enqueue(self,data):
        return self.items.append(data)
    def dequeue(self):
        if not self.is_empty():
            self.items.pop(0)
        else:
            raise IndexError("queue is empty")

    def get_front(self):
        if not self.is_empty():
            return self.items[0]
        else:
            raise IndexError("queue is empty")

    def get_rear(self):
        if not self.is_empty():
            return self.items[-1]
        else:
            raise IndexError("queue is empty")
    def size(self):
        return len(self.items)

p = Queue()
p.enqueue(32)
p.enqueue(54)
p.enqueue(43)
p.enqueue(556)
p.enqueue(4532)
p.dequeue()
p.dequeue()

print("size of queue :",p.size())
print("front element of queue :",p.get_front())
print("rear element of queue :",p.get_rear())







