# Casio CyberKit - User Instructions

## 1. Requirements

- Casio fx-9750GIII graphing calculator
- USB data cable
- Computer with USB connectivity
- All twenty Casio CyberKit Python files

No internet connection or additional Python packages are required to operate the toolkit.

## 2. Downloading and Installing

1. Navigate to the Casio CyberKit GitHub repository.
2. Click the green **Code** button.
3. Select **Download ZIP**.
4. Extract the downloaded ZIP file.
5. Connect the calculator to your computer using a USB data cable.
6. Press **F1 (USB Flash)** on the calculator.
7. Open the calculator's storage drive on your computer.
8. Copy the following twenty Python files directly into the calculator's root storage directory:

```
menu.py      EZBOT.py
subnet.py    baseconv.py
cipher.py    hashes.py
filesig.py   timecvt.py
cvss.py      entropy.py
ports.py     vlsm.py
b64.py       xorbrute.py
eventid.py   flash.py
actors.py    urlchk.py
logquiz.py   dance.py
```

9. Safely eject the calculator from your computer.
10. Disconnect the USB cable.
11. Press MENU on the calculator.
12. Navigate to PYTHON mode.
13. Highlight `menu.py` (or `EZBOT.py` for the chatbot).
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
9 Ports    10 VLSM
11 Base64  12 XOR
13 EventID 14 Flash
15 Actors  16 URLchk
17 LogQuiz 18 Dance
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

Enter the ciphertext. The program lists the most common letters with their counts and percentages, then suggests a Caesar shift by assuming the most common letter stands for E.

Example:

```
Text: HELLO WORLD
```

Output:

```
L 3 30%
O 2 20%
...
E? shift 7
```

The suggestion works best on longer English text.

---

## 7. Hash Generator

**Menu option:** 4

**File:** hashes.py

Generates CRC32, MD5 and SHA-1 values for a text string.

Example:

```
Text: abc
```

Output:

```
CRC32 352441c2
MD5
900150983cd24fb0d6963f7d28e17f72
SHA1
a9993e364706816aba3e25717850c26c9cd0d89d
```

The hashes are calculated in pure Python, so long strings may take a few seconds. MD5 and SHA-1 are included for learning and legacy analysis; they are not secure for new uses.

---

## 8. File Signature Lookup

**Menu option:** 5

**File:** filesig.py

Identifies a file type from its first bytes (magic bytes). Spaces between bytes are optional.

Example:

```
> 50 4B 03 04
```

Output:

```
ZIP/DOCX/XLSX/APK/JAR
(504B0304)
```

The database holds 45 signatures. A match suggests a likely file type; it does not prove it.

---

## 9. Timestamp Converter

**Menu option:** 6

**File:** timecvt.py

Converts forensic timestamp formats to readable UTC dates.

```
1Unix   2->Unix
3FILETIME 4FAT
5WebKit 6HFS+
```

| Option | Converts |
|---|---|
| 1 | Unix seconds to a date |
| 2 | A date (`YYYY-MM-DD HH:MM:SS`) to Unix seconds |
| 3 | Windows FILETIME (100-ns intervals since 1601) |
| 4 | FAT/DOS 32-bit date-time (shown as local time) |
| 5 | WebKit/Chrome microseconds since 1601 |
| 6 | HFS+ seconds since 1904 |

Values can be decimal, hex with `0x`, or little-endian hex with `le` (for bytes copied straight from a hex editor).

Example (option 1):

```
Secs: 1700000000
```

Output:

```
2023-11-14
22:13:20 UTC
```

---

## 10. CVSS v3.1 Calculator

**Menu option:** 7

**File:** cvss.py

Calculates a CVSS v3.1 base score. Answer each metric with its letter:

| Prompt | Metric | Choices |
|---|---|---|
| AV | Attack Vector | N, A, L, P |
| AC | Attack Complexity | L, H |
| PR | Privileges Required | N, L, H |
| UI | User Interaction | N, R |
| S | Scope | U, C |
| C / I / A | Confidentiality, Integrity, Availability | H, L, N |

Example: N, L, N, N, U, H, H, H gives:

```
Score 9.8 Critical
```

Severity bands: None 0.0, Low 0.1-3.9, Medium 4.0-6.9, High 7.0-8.9, Critical 9.0-10.0.

---

## 11. Password Entropy

**Menu option:** 8

**File:** entropy.py

Option 1 analyzes a typed password. Option 2 takes a character pool size and length (10 digits, 26 lowercase, 52 mixed case, 62 letters and digits, 95 printable).

Example (option 2, pool 62, length 12):

```
Pool 62  Len 12
Bits 71.5
1e10/s GPU:
 5111 years
1e3/s online:
 10^10 years
```

Times are theoretical and assume a random password and a fixed guessing rate.

---

## 12. Port Reference

**Menu option:** 9

**File:** ports.py

Enter a port number (`3389` gives `RDP`) or a service name (`ssh` lists matching ports). Enter `q` for a 10-question port quiz. The list holds 48 common ports.

---

## 13. VLSM and Subnet Splitting

**Menu option:** 10

**File:** vlsm.py

Enter a network such as `192.168.1.0/24`, then choose:

- **1 VLSM:** enter the host counts you need, such as `50,20,2`. Subnets are assigned largest first.
- **2 Equal split:** enter a new prefix length, such as `26`, to divide the network evenly.

Press EXE to page through results, or `q` to stop.

---

## 14. Base64

**Menu option:** 11

**File:** b64.py

```
1Text->B64 2B64->Text
3Hex->B64  4B64->Hex
```

Example (option 1): `Hello` gives `SGVsbG8=`. URL-safe and unpadded input is accepted when decoding.

---

## 15. XOR Brute Force

**Menu option:** 12

**File:** xorbrute.py

Tries all 256 single-byte XOR keys and shows the five most English-looking results. Enter hex, or `b:` followed by Base64. Optionally enter a crib (text you expect in the answer, such as `flag`) to keep only matching results.

---

## 16. Windows Event IDs

**Menu option:** 13

**File:** eventid.py

Enter an event ID (`4625` gives `Logon failed`) or a word (`logon` lists matching IDs). Enter `t` for the logon type table or `q` for a quiz. The list holds 47 Security, System, PowerShell and Defender IDs.

---

## 17. Flashcards

**Menu option:** 14

**File:** flash.py

```
1Acronyms 2OSI layer
3Attacks  (q=stop)
```

Choose a deck and how many cards to play (EXE for 10). Decks: 52 Security+ acronyms, OSI layer identification (answer 1-7, auto-checked) and 25 attack types. Enter `q` to stop a deck early.

---

## 18. Threat Actor Guide

**Menu option:** 15

**File:** actors.py

Enter a group name or alias, such as `apt28`, `cozy bear` or `lazarus`. Enter `l` to list every group.

Example:

```
> apt29
== APT29
AKA: Cozy Bear, Midnight Blizzard, ...
From: Russia SVR (foreign intel)
Goal: Espionage
Hits: Govt (Europe/NATO), research, think tanks
Known ops:
- 2019-21 SolarWinds supply chain
```

Covers APT28, APT29, Scattered Spider, Volt Typhoon, Salt Typhoon and Lazarus Group. Data comes from the threat-actor-tracker project (MITRE ATT&CK, reviewed 2026-12-07).

---

## 19. Phishing URL Checker

**Menu option:** 16

**File:** urlchk.py

Enter a URL to check it for common phishing red flags:

- No HTTPS
- `@` hiding the real host
- Unusual port
- Raw IP address instead of a domain name
- URL shortener
- Punycode (possible homograph attack)
- Risky top-level domain (such as .top, .xyz, .zip)
- Too many subdomains or hyphens
- Look-alike of a well-known brand (such as `paypa1` or `paypal.com.evil.xyz`)
- Very long URL

Example:

```
> http://paypa1-secure-login.top
Host: paypa1-secure-login.top
! No HTTPS
! Risky TLD .top
! Looks like paypal
Risk: HIGH
```

One flag is rated MEDIUM and two or more HIGH. A clean result does not prove a link is safe. The rules come from the phishing-analyzer project.

---

## 20. SSH Log Quiz

**Menu option:** 17

**File:** logquiz.py

Shows a short set of SSH log events and asks which pattern they show:

| Letter | Pattern |
|---|---|
| A | Brute force: many tries, one user |
| B | Password spray: one try each on many users |
| C | Invalid user scan: usernames that don't exist |
| D | Fails then success: a likely compromise |
| E | Normal login |

Read the log, press EXE to see the choices, then enter a letter. Press EXE on its own to finish and see your score. The patterns match what the authlog-hunter project detects.

---

## 21. Function Dance

**Menu option:** 18

**File:** dance.py

Plays a 34-move animation on the graph screen. In each move the calculator draws an equation, such as `y=x^2` or `y=x(x-2)(x+2)`, and places stick figures on the curve so the graph becomes their arms. The equation appears in the top-left corner. Moves go from simple powers through cube roots and cubics to Chebyshev polynomials, then the dance repeats once and ends with "Thanks for watching!".

Press any key after the last screen to return to the menu. Press AC/ON to stop early.

To change the speed, edit `DELAY` near the top of `dance.py` (higher is slower). `LOOPS` sets how many times the dance plays.

Inspired by the "function dance" math videos by @brian_studyyy on TikTok.

---

## 22. EZBOT Chatbot

> **Full guide:** [EZBOT.md](EZBOT.md) covers EZBOT in detail: starting and quitting, typing tips, every command, the tool names you can open, threat actor names, how input is read, and troubleshooting.

**File:** EZBOT.py (run it directly, not from the menu)

EZBOT is an offline, rule-based chatbot that can also call every CyberKit tool. It must be in the same folder as the tool files.

| Type | Result |
|---|---|
| `tools` | List the tools and example commands |
| `open <tool>` | Open a full tool, such as `open vlsm`. Press EXE on a blank line to return to chat |
| `port 22`, `event 4625` | Port or event ID lookup |
| `subnet 10.0.0.0/22` | Subnet details |
| `md5 abc`, `sha1 abc`, `crc abc` | Hash a string |
| `conv 0xFF` | Number base conversion |
| `sig 89504E47` | File signature lookup |
| `apt28`, `tell me about lazarus` | Threat actor profile |
| `url <link>` | Phishing red-flag check |
| `quiz` | SSH log quiz |
| `dance` | Function dance animation |
| `calc 2*(3+4)` | Basic math |
| `my name is ...` | EZBOT remembers your name for the session |
| `bye` | Quit |

Anything else gets a chat reply. Quick commands work inside sentences, such as `what is port 3389?`. EZBOT is not a language model; its replies come from built-in rules.

---

## 23. Troubleshooting

| Problem | Fix |
|---|---|
| `Can't load <name>.py` or ImportError | Make sure every file is in the calculator's root folder with its original name |
| MemoryError | Exit and restart the script; tools are unloaded after each use, but very long inputs use more memory |
| Hashes are slow | Normal for pure-Python hashing on the calculator; use shorter strings |
| Text is cut off | Output scrolls; use the arrow keys to review the console |
