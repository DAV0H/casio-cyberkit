# Casio CyberKit

An offline, lightweight cybersecurity toolkit designed for the Casio fx-9750GIII graphing calculator using its built-in Python environment.

## About

Casio CyberKit brings essential cybersecurity, networking, cryptography, and digital forensics utilities to a handheld graphing calculator. The project was developed with limited hardware resources in mind, without requiring an internet connection or third-party Python packages.

It is designed for cybersecurity students, IT professionals, networking enthusiasts, and anyone interested in learning cybersecurity fundamentals.

## Features

### Networking
- IPv4 subnet and CIDR calculator
- Subnet mask calculation
- Network and broadcast address identification
- First and last usable host addresses
- Usable host count
- VLSM subnet allocation by required host counts
- Equal subnet splitting to a chosen prefix length
- Database of 48 common network ports and services
- Randomized network port practice quizzes

### Cryptography
- Caesar cipher
- Caesar cipher brute-force analysis
- Vigenère cipher
- Repeating-key XOR
- Single-byte XOR brute-force with English scoring and optional known-text (crib) filter
- Atbash cipher
- Letter frequency analysis
- CRC32 checksum generation
- MD5 hash generation
- SHA-1 hash generation

### Digital Forensics
- Database of 45 file signatures and magic bytes
- File format identification
- Unix timestamp conversion
- Windows FILETIME conversion
- FAT timestamp conversion
- WebKit timestamp conversion
- HFS+ timestamp conversion
- Little-endian hexadecimal input support
- Database of 47 key Windows Security, System, PowerShell, and Defender event IDs
- Windows logon type reference
- Randomized event ID practice quizzes

### Cybersecurity
- CVSS v3.1 base score calculator
- Vulnerability severity classification
- Password entropy estimation
- Theoretical password brute-force time estimation
- Character pool analysis

### Data Conversion
- Decimal conversion
- Hexadecimal conversion
- Binary conversion
- Octal input support
- ASCII representation
- Text-to-hexadecimal conversion
- Text-to-decimal conversion
- Base64 encoding and decoding (text or hexadecimal, URL-safe and unpadded input accepted)

### Threat Intelligence and Phishing
- Threat actor pocket guide: APT28, APT29, Scattered Spider, Volt Typhoon, Salt Typhoon and Lazarus Group (aliases, origin, goals, targets, notable operations)
- Phishing URL checker: flags raw IPs, `@` tricks, shorteners, punycode, risky TLDs, brand look-alikes and more
- SSH log quiz: spot brute force, password spraying, invalid-user scans and compromises

### Function Dance
- Stick-figure animation where the arms are the graph of each equation, from `y=x^2` up to Chebyshev polynomials (34 moves)
- Uses the calculator's `casioplot` graphics; inspired by the "function dance" math videos by @brian_studyyy on TikTok

### EZBOT Chatbot
- Offline ELIZA-style chatbot (`EZBOT.py`) that reflects what you type back as questions
- Remembers your name for the session and solves simple math (`calc 2*(3+4)`)
- Built-in CyberKit link: `tools` lists the kit, `open <tool>` launches any tool
- One-line lookups inside chat: `port 3389`, `event 4625`, `subnet 10.0.0.0/22`, `md5 abc`, `sha1 abc`, `crc abc`, `conv 0xFF`, `sig 89504E47`, `url <link>`, threat actor names like `apt28`, and `quiz`

### Study
- Flashcards: 52 Security+ acronyms
- Flashcards: OSI model layer identification (auto-checked)
- Flashcards: 25 common attack types

## Supported Hardware

- Casio fx-9750GIII

Compatibility with other Casio Python-enabled calculators has not been verified.

## Installation

1. Download or clone this repository.
2. Connect the Casio fx-9750GIII to your computer using a USB cable.
3. Enter USB storage mode on the calculator.
4. Transfer all twenty Python files to the calculator's storage.
5. Safely disconnect the calculator.
6. Open Python mode.
7. Select and execute `menu.py`, or `EZBOT.py` to use the kit through the chatbot.

Full usage for every tool is in [INSTRUCTIONS.md](INSTRUCTIONS.md).

## Main Menu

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

Select the corresponding number to launch a tool.

## EZBOT

Run `EZBOT.py` to chat with an offline bot that can also call the CyberKit tools. It must sit in the same folder as the tool files.

```
EZBOT v3 + CyberKit
tools=kit  bye=quit
> what is port 3389?
RDP
> event 4625
Logon failed
> subnet 192.168.1.77/26
Net  192.168.1.64/26
...
> open cipher
```

| Command | Action |
|---|---|
| `tools` | List kit tools and example commands |
| `open <tool>` | Launch a full tool (EXE on a blank line returns to chat) |
| `port`, `event`, `subnet`, `md5`, `sha1`, `crc`, `conv`, `sig` + value | Quick one-line answer |
| `apt28`, `tell me about lazarus` | Threat actor profile |
| `url <link>` | Phishing red-flag check |
| `quiz` | SSH log quiz |
| `dance` | Function dance animation |
| `calc <expr>` | Basic math |
| `bye` | Quit |

Tools are loaded one at a time and unloaded afterward to save memory. EZBOT is a rule-based chatbot, not a language model.

**Full guide:** see [EZBOT.md](EZBOT.md) for step-by-step instructions, every command, the tool names you can open, threat actor names, chat tips and troubleshooting.

## Repository Structure

```
casio-cyberkit/
├── menu.py
├── EZBOT.py
├── subnet.py
├── baseconv.py
├── cipher.py
├── hashes.py
├── filesig.py
├── timecvt.py
├── cvss.py
├── entropy.py
├── ports.py
├── vlsm.py
├── b64.py
├── xorbrute.py
├── eventid.py
├── flash.py
├── actors.py
├── urlchk.py
├── logquiz.py
├── dance.py
├── INSTRUCTIONS.md
├── EZBOT.md
├── README.md
└── LICENSE
```

## Design

- Modular Python architecture
- Offline functionality
- No third-party dependencies
- Compact, calculator-friendly interface
- Dynamic module loading
- Memory cleanup between utilities
- Pure Python implementations of hashing algorithms

## Project Goals

The goal of this project is to demonstrate how cybersecurity concepts and practical IT utilities can be implemented on resource-constrained hardware. It also provides a portable learning and reference tool for networking, cybersecurity, and digital forensics.

## Limitations

This project is intended for educational and reference purposes. It does not perform live network scanning, interact with external systems, or replace professional cybersecurity and forensic software.

MD5, SHA-1, XOR, and classical ciphers are included for educational and legacy analysis purposes, not modern secure encryption.

Password cracking times are theoretical estimates and assume randomly generated passwords and fixed guessing rates. File signatures provide possible file type matches rather than definitive identification.

## License

Released under the MIT License.

## Author

Cybersecurity student and technology enthusiast.

GitHub: https://github.com/DAV0H

Contributions, bug reports, and suggestions are welcome.
