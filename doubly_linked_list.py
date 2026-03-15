class Node:
    def __init__(self,prev=None,item=None,next=None):
        self.prev = prev
        self.item = item
        self.next = next

    class DLL:
        def __init__(self,start):
            self.start=None
        def is_empty(self):
            return self.start==None
        def insert_at_start(self,data):
            n = Node(None,data,self.start)
            self.start.prev=n
            if not self.is_empty():
                self.start.prev=n
            self.start=n
        def insert_at_last(self,data):
            temp = self.start
            if self.start==None:
                while temp!=None:
                    temp=temp.next
            n = None(temp,data,None)
            if temp==None:
                self.start=n
            else:
                temp.next=n
