student = {
    "name": "Ali",
    "age": 20,
    "address": {
        "city": "Toshkent",
        "street": "Amir Temur"
    }
}

print("1. Talabaning shahri:", student["address"]["city"])

original = {
    "name": "Ali",
    "age": 20
}

copy_dict = original.copy()
copy_dict["age"] = 25

print("\n2. Original dictionary:", original)
print("O'zgartirilgan nusxa:", copy_dict)

data = {
    "name": "Ali",
    "age": 20,
    "city": "Toshkent"
}

key = input("\n3. Kalit kiriting: ")

if key in data:
    print("Qiymat:", data[key])
else:
    print("Bunday kalit yo'q")

person = {
    "name": "Ali",
    "age": 20
}

person.update({"city": "Toshkent", "age": 21})
print("\n4. Yangilangan dictionary:", person)

info = {
    "name": "Ali",
    "age": 20
}

info.clear()
if not info:
    print("\n5. Dictionary bo'sh")
else:
    print("Dictionary bo'sh emas")