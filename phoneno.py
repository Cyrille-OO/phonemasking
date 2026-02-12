#Ask for users number

phone_number = input("Enter your number: ")

#Check if the number is in digits

try:
    int(phone_number)

except ValueError:
    print("Enter only digits!")
#Check if it is 10 digits
else:
    if len(phone_number) !=10:
        print("Number should be 10 digits!")
#now mask and print
    else:
        print(f"*******{phone_number[7:]}")