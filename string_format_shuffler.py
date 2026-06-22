"""Script : string_format_shuffler.py (String Methods & Indexing)
Concepts used: String slicing, step arguments ([::-1]), string methods, and format specifiers.

What it does:

Ask the user to input a phrase or username.

Print the phrase completely reversed using string slicing.

Print the phrase with all spaces removed and converted to uppercase.

Take a total character count and display it cleanly using a format specifier (e.g., center-aligned inside a block of 20 dashes like --- 12 ---)."""


def reverse(string):
    return string[::-1]

def split_and_uppercase(string):
    return string.replace(" ","").upper()
    

phrase=input("Enter a phrase/username\n")

output=""

while True:
    print("What kind of action would you like to implement on your string?")
    action=int(input("""1. Reverse 
2. Print with all spaces removed and converted to uppercase
3. Print total character count
4."Exit"\n"""))

    if(action==1):
        output=reverse(phrase)
        print(output)
    
    elif(action==2):
        output=split_and_uppercase(phrase)
        print(output)

    elif(action==3):
        length=len(phrase)
        print(f"Length of your given phrase is {length}")

    elif(action==4):
        break
    else:
        print("Enter a valid input")

print("Have a nice day")