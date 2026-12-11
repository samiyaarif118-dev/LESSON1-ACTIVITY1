#Lists
num = [65, 34,76,453,54]
print(num)
num = ["Samiya", 98, False, 543,9, 65]
print(num)

print("element", num[3])

print(num[2:4])

num.remove(False)
print(num)

num.append(True)
print(num)
fruits = ["Kiwi", "Apple", "Watermelon", "Banana"]
fruits.reverse()
print(fruits)
fruits.sort()
print(fruits)

for fruit in fruits:
    print(fruit)


#Dictionaries
students = ["Samiya", "Arda", "Hafsa", "Alex"]
age = [14, 16, 16, 18]
student_info = dict(zip(students, age))
print(student_info)

student = {"Name": "Haniya", "Age": 14, "Grade": 9}
print(student)

print("Name:", student.get("Name"))

student["Grade"] = 8
print(student)

student["City"] = "Stockholm"
print(student)

student.pop("Age")
print(student)

print("length of student", len(student))





  