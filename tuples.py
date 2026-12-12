#tuples
tuples = ("Haniya", 908, False, 67, 898.98)
print(tuples)
tuple = ("My name is")
tuple1 = ("Samiya")
print(tuple + tuple1)

tuple2 = (45, 48, 23,90,43)
print(tuple2[1])
print(tuple2[0:3])

Food = ("Pasta", "Fries", "Pizza")
snacks = ("Chips", "cookies", "Nuts")
all = (Food, snacks)
print(all)
print(all[0][2])
print(all[1][0])


#sets
set1 = {56,878,34,78,87,34,56}
print(set1)

set1.add(10)
print(set1)

set1.remove(878)
set1.discard(34)
print(set1)

set2 = {12, 13,14,15,16,17}
set3 = {12,14,18,20,22}

print(set2.union(set3))
print(set2.intersection(set3))
print(set2.difference(set3))
print(set2.symmetric_difference(set3))




