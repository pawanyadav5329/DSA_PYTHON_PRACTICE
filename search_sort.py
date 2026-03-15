def search_sort(l):
    n = len(l)
    for i in range(n):
        min_index = i
        for j in range(i+1,n):
            if l[j] < l[min_index]:
                min_index = j
        l[i],l[min_index]= l[min_index],l[i]        
    

l=[11,2,16,35,21,20]
print(l)
search_sort(l)
print(l)