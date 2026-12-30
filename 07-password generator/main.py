import random
import string

print(" 1 - Should I include uppercase letters?")
print(" 2 - Should I include lowercase letters?")
print(" 3 - Should I include symbols?")
print(" 4 - Should I include numbers?")
print("Enter any number beside 1-4 to finish selection")

character_list = ""
password = []

while True:
    choice = int(input("Pick a number: "))
    if choice == 1:
        if string.ascii_uppercase not in character_list:
            character_list += string.ascii_uppercase
            password.append(random.choice(string.ascii_uppercase)) # 1 obavezan znak
    elif choice == 2:
        if string.ascii_lowercase not in character_list:
            character_list += string.ascii_lowercase
            password.append(random.choice(string.ascii_lowercase)) # 1 obavezan znak
    elif choice == 3:
        if string.punctuation not in character_list:
            character_list += string.punctuation
            password.append(random.choice(string.punctuation))     # 1 obavezan znak
    elif choice == 4:
        if string.digits not in character_list:
            character_list += string.digits
            password.append(random.choice(string.digits))          # 1 obavezan znak
    else:
        if character_list == "":
            print("You must pick at least one option (1-4)!")
        else:
            break

password_length = int(input("Please enter desired length(4-12): "))
while password_length < 4 or password_length > 12:
    password_length = int(input("Invalid length! Please enter desired length(4-12): "))

for i in range(password_length - len(password)):
    randomchar = random.choice(character_list)
    password.append(randomchar)

random.shuffle(password)
print("".join(password))
