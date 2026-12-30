L=[1,5,60.94,5,3,2,6677,43,33490,222]
Sum=0

for i in L:
    Sum+=i
print("Sum of all elements in the list:", Sum)

avg=Sum/len(L)
print("Average of all elements in the list:", avg)

L.sort()
print("Smallest element in the list:", L[0])
print("Largest element in the list:", L[-1])