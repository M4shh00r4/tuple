#Create tuple with different data types
tuplex = ("tuple", False, 3.2, 1)
print(tuplex)


#creat a tuple
tuplex = (4, 6, 2, 8, 3, 1)
print(tuplex)


#tuples are immutable, so you can not add new elements
#using merge of tuples with + operator you can add an element and it will create the new tuple
tuplex = tuplex + (9,)
print(tuplex)


#Counts the number of occurrences of item 50 from the tuple
tuple1 = (50, 10, 60, 70, 50)
print(tuple1.count(50))

#create a tuple
tuplex = (2, 4, 3, 5, 4, 6, 7, 8, 6, 1)
#used tuple[start:stop] the start index is inclusive and the tsop index is excluxive
_slice = tuplex[3:8]

print(_slice)
#if the start index isn't defined, is taken from the beginng of the tuple
_slice = tuplex[:6]
print(_slice)