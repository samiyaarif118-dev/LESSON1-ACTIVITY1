student = ("Sara", 10, "A")

print("Name:", student[0])
print("Class:", student[1:3])

wed_list = ["English", "Sports", "Math", "English", "Physics"]
thu_list = ["English", "History", "Math", "Computer", "History"]

wed = set(wed_list)
thu = set(thu_list)
print("Wednesday:", len(wed), sorted(wed))

wed.discard("Drawing")
thu.add("Science")
wed.discard("Music")
print("Wednesday:", sorted(wed))
print("Thursday:", sorted(thu))

print("Both days:", sorted(wed & thu))
print("All subjects:", sorted(wed | thu))
print("Only Wednesday:", sorted(wed - thu))
print("Only one day:", sorted(wed ^ thu))