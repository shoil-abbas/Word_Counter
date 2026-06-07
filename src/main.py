# Program to count words in a text file
file_name = input("Enter file name : ")
try:
    with open(file_name, "r") as file:
        content = file.read()

    words = content.split()  # Split the content into words
    word_count = len(words)  # Count the number of words

    print(f"The number of words in the file '{file_name}' is: {word_count}")
except FileNotFoundError:
    print(f"Error: The file '{file_name}' was not found.")
except Exception as e:
    print(f"An error occurred: {e}")