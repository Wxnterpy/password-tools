from random import choice

lowercase = ["a", "b", "c", "d","e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
uppercase = ["A", "B", "C", "D","E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
numbers = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]
special_characters = ["!", "?", ",", ".", "@", "#", "£", "$", "%", "&", "*"]

special_characters_yes_no = input("Should your password have special_characters in it for more security? (Only yes or no): ")

if special_characters_yes_no.lower() == "yes":
    all_possible_characters = lowercase + uppercase + numbers + special_characters
elif special_characters_yes_no.lower() == "no":
    all_possible_characters = lowercase + uppercase + numbers
else:
    print("Please only enter yes or no. Please restart the script!")

length = int(input("Please enter how long your password should be (example: 12): "))

password = ""
for _ in range(length):
    random_character = choice(all_possible_characters)
    password += random_character

print("Your generated password is:\n")
print(password)