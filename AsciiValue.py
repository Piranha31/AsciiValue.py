print("="*50)
print("Welcome to ascii Finder py.")
print("="*50)
a = input("Enter a single character: ")

# We only run the code if the validation passes!
if type(a) is str and len(a) == 1:
    print("valid input!😁")
    
    ascVal = ord(a)

    print("the letter you gave: " + a)
    # Fixed: Wrapped ascVal in str() so it can merge with text
    print("the ascii value of your letter is " + str(ascVal))

    # Identify character type using ASCII ranges
    if ascVal >= 65 and ascVal <= 90:
        print("Type: Uppercase Letter")

    elif ascVal >= 97 and ascVal <= 122:
        print("Type: Lowercase Letter")

    elif ascVal >= 48 and ascVal <= 57:
        print("Type: Digit")

    elif ascVal == 32:
        print("Type: Space")

    else:
        print("Type: Special Character")

else:
    print("Plz enter only SINGLE CHARACTER!🥲")