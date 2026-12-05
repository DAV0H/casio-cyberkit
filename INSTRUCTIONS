# Casio CyberKit - User Instructions

## 1. Requirements

- Casio fx-9750GIII graphing calculator
- USB data cable
- Computer with USB connectivity
- All ten Casio CyberKit Python files

No internet connection or additional Python packages are required to operate the toolkit.

## 2. Downloading and Installing

1. Navigate to the Casio CyberKit GitHub repository.
2. Click the green **Code** button.
3. Select **Download ZIP**.
4. Extract the downloaded ZIP file.
5. Connect the calculator to your computer using a USB data cable.
6. Press **F1 (USB Flash)** on the calculator.
7. Open the calculator's storage drive on your computer.
8. Copy the following ten Python files directly into the calculator's root storage directory:

```
baseconv.py
cipher.py
cvss.py
entropy.py
filesig.py
hashes.py
menu.py
ports.py
subnet.py
timecvt.py
```

9. Safely eject the calculator from your computer.
10. Disconnect the USB cable.
11. Press MENU on the calculator.
12. Navigate to PYTHON mode.
13. Highlight `menu.py`.
14. Press F1 (RUN).

Do not rename the Python files or place them in separate directories. The main launcher imports each module using its original filename.

## 3. Main Menu

After running `menu.py`, the following menu will appear:

```
== CYBER KIT ==
1 Subnet   2 Base
3 Cipher   4 Hash
5 FileSig  6 Time
7 CVSS     8 Entropy
9 Ports
# (EXE=quit):
```

Enter the number corresponding to the desired utility and press EXE.

To return to the main menu, leave the utility's main input prompt blank and press EXE.

To exit Casio CyberKit, press EXE at the main menu without entering a selection.

---

## 4. IPv4 Subnet Calculator

**Menu option:** 1

**File:** subnet.py

Calculates IPv4 network information using an IP address and CIDR prefix.

### Usage

Enter an IPv4 address followed by its CIDR prefix.

Example:

```
192.168.1.75/26
```

Output:

```
Net  192.168.1.64/26
Mask 255.255.255.192
Bc   192.168.1.127
1st  192.168.1.65
Last 192.168.1.126
Hosts 62
```

### Output Definitions

| Field | Description |
|---|---|
| Net | Network address |
| Mask | Subnet mask |
| Bc | Broadcast address |
| 1st | First usable host |
| Last | Last usable host |
| Hosts | Number of usable host addresses |

If no CIDR prefix is entered, the calculator defaults to /24.

CIDR prefixes from /0 through /32 are supported. The /31 prefix is treated as a point-to-point network, while /32 represents a single host address.

### Applications

- CCNA preparation
- Network+ preparation
- Network addressing
- Subnet verification
- Network planning

---

## 5. Number Base Converter

**Menu option:** 2

**File:** baseconv.py

Converts numbers between different numbering systems and provides printable ASCII representations.

### Supported Input Formats

| Format | Example |
|---|---|
| Decimal | 255 |
| Hexadecimal | 0xFF |
| Binary | 0b11111111 |
| Octal | 0o377 |
| Text | t:Hello |

### Example 1: Number Conversion

Input:

```
0x41
```

Output:

```
Dec 65
Hex 41
Bin 1000001
Asc A
```

### Example 2: Text Conversion

Input:

```
t:Hello
```

Output:

```
Hex 48 65 6C 6C 6F
Dec 310939249775
```

Text input is case-sensitive. Non-printable bytes in numeric ASCII output are represented by periods.

Octal values are accepted as input, but octal output is not currently displayed.

### Applications

- Binary and hexadecimal calculations
- ASCII analysis
- Packet analysis
- Digital forensics
- Networking fundamentals

---

## 6. Cryptography Toolkit

**Menu option:** 3

**File:** cipher.py

Provides several classical cryptographic algorithms and basic cryptanalysis utilities.

### Cipher Menu

```
1Caesar 2Brute
3Vigen  4XOR
5Atbash 6Freq
```

### 6.1 Caesar Cipher

Select option 1.

Enter the plaintext and a numerical shift value.

Example:

```
Text: HELLO
Shift: 3
```

Output:

```
KHOOR
```

To decrypt, enter the encrypted text and a negative shift value.

```
Text: KHOOR
Shift: -3
```

Output:

```
HELLO
```

### 6.2 Caesar Brute Force

Select option 2.

Enter the encrypted text.

Example:

```
KHOOR
```

The program displays all 25 possible nonzero Caesar shifts.

Press EXE when prompted to continue through the results.

### 6.3 Vigenere Cipher

Select option 3.

Enter `e` to encrypt or `d` to decrypt.

Example:

```
e/d: e
Text: ATTACKATDAWN
Key: LEMON
```

Output:

```
LXFOPVEFRNHR
```

To decrypt:

```
e/d: d
Text: LXFOPVEFRNHR
Key: LEMON
```

Output:

```
ATTACKATDAWN
```

### 6.4 XOR Cipher

Select option 4.

Enter `e` to encrypt or `d` to decrypt.

Example:

```
e/d: e
Text: HELLO
Key: KEY
```

Output:

```
030015070A
```

To decrypt, enter the hexadecimal ciphertext and the original key.

```
e/d: d
Hex: 030015070A
Key: KEY
```

Output:

```
HELLO
```

Non-printable decoded characters are displayed as periods.

### 6.5 Atbash Cipher

Select option 5.

Enter the text to encode or decode.

Example:

```
HELLO
```

Output:

```
SVOOL
```

Atbash reverses the alphabet. The same operation is used for encryption and decryption.

### 6.6 Frequency Analysis

Select option 6.

Enter the
