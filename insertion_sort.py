def insertion_sort(list1):
    n=len(list1)
    for i in range(n):
        min_index = i
        for j in range(i+1,min_index,-1):
            if list1[j]<list1[i]:
                list1[j],list1[min_index]=list1[min_index],list1[j]


                
l=[12,32,4,5,1,45,67,43]
insertion_sort(l)
print(l)                