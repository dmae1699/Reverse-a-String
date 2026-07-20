#Write a program to reverse the string entered by the user.

reverse_string = str(input("Enter the string you wish to reverse: "))

for i in reversed(reverse_string):
    print(i,end="")