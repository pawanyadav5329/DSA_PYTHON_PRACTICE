# my thought for building logic..
# l = [21,31,45,11,24,78,9,23,324]
# l1=len(l)
# def bubble(self,temp):
#     self.temp = temp
#     for i in l1:
#         if l[i] > l[i+1]:
#             l[i] == l[i+1]
#         elif l[i] < l[i+1]:
#             print(l) 

# how sir think for making logic...

def bubble_sort(int_list):
    for r in range(1,len(int_list)):
        for i in range(len(int_list)-r):
            if int_list[i] > int_list[i+1]:
                int_list[i],int_list[i+1]=int_list[i+1],int_list[i]

l = [21,31,45,11,24,78,9,23,324]
print("bubble sorting - ")
print('normal list : ',l)
bubble_sort(l)
print('sorted_list :',l)


# modified bubble sort...

def modified_bubble_sort(int_list):
    flag=False
    for r in range(1,len(int_list)):
        flag=False
        for i in range(len(int_list)-r):
            if int_list[i] > int_list[i+1]:
                int_list[i],int_list[i+1]=int_list[i+1],int_list[i]
                flag=True
        if not flag:
            break

l = [21,31,45,11,24,78,9,23,324]
print("bubble sorting - ")
print('normal list : ',l)
modified_bubble_sort(l)
print('sorted_list :',l)

print(min(l))