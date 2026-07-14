def caesar_cipher(text, shift, mode):
    result = ""
    
    if mode == "decrypt":
        shift = -shift
        
    for char in text:
        if char.isupper():
            shifted_pos = (ord(char) - ord('A') + shift) % 26
            result += chr(shifted_pos + ord('A'))
        elif char.islower():
            shifted_pos = (ord(char) - ord('a') + shift) % 26
            result += chr(shifted_pos + ord('a'))
        else:
            result += char
            
    return result

while True:
    print("\n--- Caesar Cipher Tool ---")
    choice = input("Enter 'encrypt', 'decrypt', or 'exit': ").strip().lower()
    
    if choice == "exit":
        print("Goodbye!")
        break
        
    if choice == "encrypt" or choice == "decrypt":
        user_message = input("Enter your message: ")
        shift_value = int(input("Enter shift number: "))
        
        output = caesar_cipher(user_message, shift_value, choice)
        print("Result: " + output)
    else:
        print("Invalid choice, please try again.")