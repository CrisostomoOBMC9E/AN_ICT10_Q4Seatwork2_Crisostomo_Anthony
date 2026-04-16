# Create a class named Classmate
class Classmate:
    def __init__(self, name, section, favorite_subject):
        self.name = name
        self.section = section
        self.favorite_subject = favorite_subject

    # Method to introduce
    def introduce(self):
        print("Hi! I am " + self.name + " from " + self.section + ". My favorite subject is " + self.favorite_subject + ".")


# Create at least 5 classmates
classmates = [
    Classmate("Anthony", "Emerald", "Math"),
    Classmate("Jean", "Ruby", "Science"),
    Classmate("Hariette", "Sapphire", "English"),
    Classmate("Jubilee", "Sapphire", "C.A.T"),
    Classmate("Vivian", "Onyx", "I.C.T"),
    Classmate("Luisito", "Topaz", "Physical Education"),
    Classmate("Renn", "Ruby", "Social Studies"),
    Classmate("Josua", "Emerald", "Music&Arts")
]
# Display all introductions using a loop
print("=== Classmate Introductions ===")
print("")
for student in classmates:
    student.introduce()

# Allow user input to add a new classmate
print("=== Add a New Classmate ===")
name = input("Enter the classmate name: ")
section = input("Enter the classmate section: ")
favorite_subject = input("Enter the classmate's favorite subject: ")

new_classmate = Classmate(name, section, favorite_subject)
classmates.append(new_classmate)

# Show updated list
print("\n=== Updated Classmate List ===")
print("")
for student in classmates:
    student.introduce()

print("\n