
# Matthew Cires
# CMP 131
# Week 11
# Lab 1
# Text File Operations
# Date: 12/11/2026

def main():

    print("-----------------------------------")
    print("TEXT FILE OPERATIONS PROGRAM")
    print("-----------------------------------")

    original = input("Enter original file content: ")

   
    with open("my_file.txt", "w") as file:
        file.write(original)

    with open("my_file.txt", "r") as file:
        print("\nOriginal File Content:")
        print(file.read())

    additional = input("\nEnter additional content: ")

   
    with open("my_file.txt", "a") as file:
        file.write("\n" + additional)

    with open("my_file.txt", "r") as file:
        print("\nUpdated File Content:")
        print(file.read())

    print("\nFile operations completed successfully.")


main()
