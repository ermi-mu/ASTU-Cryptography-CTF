# XOR Decryption Tool

A Python-based tool for decrypting single-byte XOR-encrypted messages using a user-provided key.

## About the Project

Developed for the **ASTU Excellence Club – Cybersecurity Bootcamp, Cryptography CTF (Mission 04)**.

The objective is to build a reusable Python program that accepts an XOR key and hexadecimal ciphertext, performs XOR decryption, and displays the recovered plaintext.

## Features

- Accepts different XOR keys.
- Accepts hexadecimal ciphertext.
- Converts HEX into bytes.
- Performs single-byte XOR decryption.
- Displays decrypted plaintext.
- Does not hardcode challenge answers.

## Requirements

- Python 3
- Linux, Windows, or macOS
- No external Python libraries required.

## Project Structure

```text
XOR-Decryption-Tool/
├── mission04_find_key.py
├── mission04-terminal.png
└── README.md
```

## How to Run

Clone the repository:

```bash
git clone https://github.com/ermi-mu/XOR-Decryption-Tool.git
```

Navigate into the directory:

```bash
cd XOR-Decryption-Tool
```

Run the program:

```bash
python3 mission04_find_key.py
```

Enter the XOR key and ciphertext when prompted.

## Testing and Results

### Test 1 – ASTU Cryptography CTF Mission 04

**Input:**

```text
Enter XOR key: 42
Enter ciphertext (HEX): 4b595e5f6f695152455875444f4f4e59754b75414f5357
```

**Output:**

```text
Decrypted message: astuEC{xor_needs_a_key}
```

**Recovered Flag:**

```text
astuEC{xor_needs_a_key}
```

### Test 2 – Simple XOR Test

**Input:**

```text
Enter XOR key: 1
Enter ciphertext (HEX): 69646d6d6e
```

**Output:**

```text
Decrypted message: hello
```

## Terminal Execution Evidence

The following screenshot demonstrates successful execution of the XOR decryption program.

![Mission 04 Terminal Screenshot](mission04-terminal.png)

## How XOR Decryption Works

XOR stands for Exclusive OR. It is a bitwise operation.

| Bit A | Bit B | Result |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

The important property of XOR is that applying the same key twice restores the original value.

```text
Plaintext XOR Key = Ciphertext
Ciphertext XOR Key = Plaintext
```

## Learning Outcomes

- Understanding single-byte XOR encryption.
- Converting hexadecimal strings into bytes using Python.
- Performing XOR operations on byte values.
- Accepting user input in Python.
- Developing and testing a reusable decryption tool.

## Author

**Ermias Mulugeta**

GitHub: https://github.com/ermi-mu

ASTU Excellence Club – Cybersecurity Bootcamp

Cryptography CTF – Mission 04
