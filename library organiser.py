titles = ["The Hobbit", "Coraline", "Percy Jackson", "Hatchet"]

titles.append("Zootopia")
if "Coraline" in titles:
    titles.remove("Coraline")
titles.sort()

print("Shelf count:", len(titles), titles)
print("First title:", titles[0], "| Last title:", titles[-1])

aisles = ["H1", "P2", "T1", "Z3"]

aisle_lookup = dict(zip(titles, aisles))
print("Aisle lookup:", aisle_lookup)


def find_aisle(book_title):
    return aisle_lookup.get(book_title, "Not in this library")


for query in ["Hatchet", "Narnia"]:
    print(query, "->", find_aisle(query))

staff_member = {"name": "Mr. Daniel", "desk": "Main Hall"}
staff_member["desk"] = "Study Zone"
staff_member["books_today"] = len(titles)
print("Staff info:", staff_member)