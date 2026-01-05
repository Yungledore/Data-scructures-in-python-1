lst = ['Apple', 'Guava', 'Mango', 'Banana', 'Kiwi']

print("length of list : ", len(lst))
print("first element : ", lst[0])
print("last element : ", lst[-1])

lst.append('Papaya')
print("Updated list : ", lst)

lst.remove('Guava')
print("Updated list : ", lst)

lst.sort()
print("sorted list : ", lst)

lst.pop(1)
print("updated list : ", lst)

lst.reverse()
print("Reversed list : ", lst)
print("Multiplication list : ", lst*2)

lst = lst[:4]
print("Sliced list : ", lst)

lst.clear()
print("Updated list : ", lst)
