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
4. Transfer all fifteen Python files to the calculator's storage.
5. Safely disconnect the calculator.
6. Open Python mode.
7. Select and execute `menu.py`.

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
# (EXE=quit):
```

Select the corresponding number to launch a tool.

## Repository Structure

```
casio-cyberkit/
├── menu.py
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
