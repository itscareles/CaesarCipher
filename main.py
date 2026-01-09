def caesar(text, shift, encrypt=True):
    if not isinstance(shift, int):
        return 'Shift must be an integer value.'

    # Allow shifts larger than 25
    shift = shift % 26
    if shift == 0:
        return text  # shift 0 doesn't change anything
    
    alphabet = 'abcdefghijklmnopqrstuvwxyz'

    if not encrypt:
        shift = - shift

    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())
    encrypted_text = text.translate(translation_table)
    return encrypted_text 

def encrypt(text,shift):  
    return caesar(text,shift)
def decrypt(text,shift):
    return caesar(text,shift,encrypt=False)

def get_text():
    while True:
        text = input("Enter your text: ").strip()
        if not text:
            print("Text cannot be empty. Please try again.")
        elif not all(char.isalpha() or char.isspace() for char in text):
            print("Text can only contain letters and spaces. Please try again.")
        else:
            return text

def get_shift():
    while True:
        try:
            shift = int(input("Enter the shift (1-25 or more): "))
            return shift
        except ValueError:
            print("Invalid shift! Please enter an integer.")


def get_mode():
    while True:
        mode = input("Enter 'encrypt' or 'decrypt' (or e/d): ").strip().lower()
        if mode == "e":
            return "encrypt"
        elif mode == "d":
            return "decrypt"
        elif mode in ("encrypt", "decrypt"):
            return mode
        else:
            print("Invalid mode! Please enter 'encrypt', 'decrypt', 'e', or 'd'.")


def continue_program():
    while True:
        cont = input("Do you want to continue? (y/n): ").strip().lower()
        if cont in ("y", "n"):
            return cont
        print("Please enter only 'y' or 'n'.")

 #LOOP PRINCIPAL:       

print("Welcome to the Caesar Cipher!")
print("-----------------------------")

while True:
    text = get_text()
    shift = get_shift()
    mode = get_mode()

    if mode == "encrypt":
        result = encrypt(text, shift)
    else:
        result = decrypt(text, shift)

    print("-----------------------------")
    print(f"Result: {result}")
    print("-----------------------------")

    cont = continue_program()
    if cont == "n":
        print("Exiting the program. Goodbye!")
        break
