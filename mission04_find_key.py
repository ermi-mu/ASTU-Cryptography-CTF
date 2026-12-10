
# ASTU Cryptography CTF
# XOR Decryption Tool
# Decrypts hexadecimal ciphertext using a single-byte XOR key.

try:
    # Get the XOR key from the user.
    key = int(input("Enter XOR key: "))

    # Validate the key (one byte = 0 to 255).
    if not 0 <= key <= 255:
        raise ValueError("Key must be between 0 and 255.")

    # Get hexadecimal ciphertext from the user.
    ciphertext_hex = input("Enter ciphertext (HEX): ").strip()

    # Convert hexadecimal text into bytes.
    ciphertext = bytes.fromhex(ciphertext_hex)

    # XOR each ciphertext byte with the key.
    plaintext = bytes(byte ^ key for byte in ciphertext)

    # Display the decrypted message.
    print("Decrypted message:", plaintext.decode("utf-8", errors="replace"))

except ValueError as error:
    print("Input error:", error)
