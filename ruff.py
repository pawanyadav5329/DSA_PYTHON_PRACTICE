# Recursion function for sum of first N natural number.
from zipfile import crc32

#
# class Atm:
#     def __init__(self,name):
#         self.name=name
#
# a=Atm("pawan")
# print(a.name)

# class Student:
#     def __init__(self,name,age):
#         self.a=name
#         self.b=age
#     def intro(self):
#         print("i am {name} and i am {age} year's old.".format(name=self.a,age=self.b))
#
# c1=Student("pawan",21)
# c2=Student("mayank",31)
# c3=Student("shubam",25)
#
# l=[c1,c2,c3]
# for i in l:
#     i.intro()

# l=[50,20,70,60,30,80,100]

#
# class Node:
#     def __init__(self,item=None,left=None,right=None):
#         self.item = item
#         self.left = left
#         self.right = right
#
# class BST:
#     def __init__(self,root):
#         self.root = root
#
#     def insert_data(self,data):
#         n=Node(data)
#         self.root=n
#         if data>=self.root:
#             pass
#         else:
#             pass
#
# def modify_list(lst):
#     print("ID inside function :",id(lst))
#     lst.append(100)
#     lst[0]=967
#     print("list inside function : ",lst)
#     print("ID inside function after : ",id(lst))
#
# my_list = [1,2,3,4,5]
# print("original list :",my_list)
# print("ID before function : ",id(my_list))
#
# modify_list(my_list)
# print("list outside function : ",my_list)
# print("ID outside function : ",id(my_list))

# from array import *
# a=array("b",[1,2,3,4,5])
# a.append(20)
# a.extend([33,21,24])
# print(a.index(24))
# a.insert(0,67)
# a.pop(1)
# a.remove(20)
# a.reverse()
# b=type(a.tolist())
# print(b)

# from numpy import *
# a=array([1,21,54,33,67,24,10,11])
# a.sort()
# # print(a)
# b=[1,"pawan",1.234,"yadav",2,34,456,56]
# c=not b.remove(type(int))
# print(c)

if __name__ == '__main__':
    n=int(input())
    student_marks={}
    for _ in range(n):
        name, *line = input().split()
        scores = list(map(float, line))
        student_marks[name] = scores
    query_name = input()
    avg = scores/3
    











