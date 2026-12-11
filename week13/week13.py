# ages = {"Ayşe":20, "Can":19, "Zeynep":21}

# empty ={}
# print(ages)
# print(len(ages))
#
# print(ages["Ayşe"])
# for key in ages.keys():
#     print(key)
#
# for value in ages.values():
#     print(value)
#
# for key, value in ages.items():
#     print(key, value)




#Lab Exercises
#1
# text = input("Please enter a sentence: ")
# text = text.lower()
# counts = {}
# for char in text:
#     if char.isalpha():
#         if char in counts:
#             counts[char] += 1
#         else:
#             counts[char] = 1
# for char in sorted(counts):
#     print(char, counts[char])

# def add_fruit(inventory, fruit, quantity=0):
#     if fruit in inventory:
#         inventory[fruit] += quantity
#     else:
#         inventory[fruit] = quantity
#
# new_inventory = {}
# add_fruit(new_inventory, "strawberries", 10)
# print("strawberries" in new_inventory)
# print(new_inventory["strawberries"])
#
# add_fruit(new_inventory, "strawberries", 25)
# print(new_inventory["strawberries"])
#
# add_fruit(new_inventory, "bananas",)
# print(new_inventory["bananas"])

# def translator(sentence):
#     tranlations ={
#         "sir": "matey",
#         "hotel": "fleabag inn",
#         "student": "swabbie",
#         "boy": "matey",
#         "madam": "proud beauty",
#         "professor": "foul blaggart",
#         "hello": "avast",
#         "students": "swabbies"
#     }
#     words = sentence.split()
#     result = []
#     for word in words:
#         if word in tranlations:
#             result.append(tranlations[word])
#         else:
#             result.append(word)
#     return " ".join(result)
#
# print(translator("hello there students"))
