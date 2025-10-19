def caesar_cipher(text, shift, mode):
    result = ""
    shift = shift % 26
    
    for char in text:
        if char.isalpha():  # Only shift alphabetic characters
            base = ord('A') if char.isupper() else ord('a')
            if mode == 'encrypt':
                result += chr((ord(char) - base + shift) % 26 + base)
            elif mode == 'decrypt':
                result += chr((ord(char) - base - shift) % 26 + base)
        else:
            result += char  # Non-alphabetic characters stay the same
    
    return result

print("=== Caesar Cipher ===")
message = input("Enter your message: ")
shift = int(input("Enter shift value (e.g., 3): "))
mode = input("Type 'encrypt' or 'decrypt': ").lower()

if mode not in ['encrypt', 'decrypt']:
    print("Invalid mode! Please type 'encrypt' or 'decrypt'.")
else:
    output = caesar_cipher(message, shift, mode)
    print(f"\nResult ({mode.title()}ed Message): {output}")
