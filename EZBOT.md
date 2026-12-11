# EZBOT User Guide

EZBOT is an offline chatbot for the Casio fx-9750GIII. You can chat with it, and you can also use it as a shortcut to every Casio CyberKit tool: ask "what is port 3389" and it answers from the kit, without going through the menu.

EZBOT is rule-based, in the style of the classic ELIZA program. It is not a language model. It matches keywords in what you type and answers from fixed rules, so the commands below work exactly as written.

---

## Contents

1. [Installing](#1-installing)
2. [Starting and quitting](#2-starting-and-quitting)
3. [Typing on the calculator](#3-typing-on-the-calculator)
4. [Command reference](#4-command-reference)
5. [Quick commands](#5-quick-commands)
6. [Opening a full tool](#6-opening-a-full-tool)
7. [Threat actor lookups](#7-threat-actor-lookups)
8. [Phishing URL check and the SSH log quiz](#8-phishing-url-check-and-the-ssh-log-quiz)
9. [Calculator](#9-calculator)
10. [Chatting](#10-chatting)
11. [How EZBOT reads your input](#11-how-ezbot-reads-your-input)
12. [Messages and troubleshooting](#12-messages-and-troubleshooting)
13. [Example session](#13-example-session)

---

## 1. Installing

EZBOT runs by itself, but it can only use the CyberKit tools if their files are in the **same folder** as `EZBOT.py`.

1. Download the repository (green **Code** button, then **Download ZIP**) and extract it.
2. Connect the calculator by USB and press **F1 (USB Flash)**.
3. Copy `EZBOT.py` **and** all the tool files into the calculator's root storage folder:

```
EZBOT.py     menu.py
subnet.py    baseconv.py
cipher.py    hashes.py
filesig.py   timecvt.py
cvss.py      entropy.py
ports.py     vlsm.py
b64.py       xorbrute.py
eventid.py   flash.py
actors.py    urlchk.py
logquiz.py
```

4. Eject the calculator safely and unplug the cable.

If a tool file is missing, chatting still works. Only that tool fails, with a `Can't load <name>.py` message.

---

## 2. Starting and quitting

**To start:**

1. Press **MENU** and open **PYTHON**.
2. Highlight `EZBOT.py` in the file list.
3. Press **F1 (RUN)**.

You'll see:

```
EZBOT v3 + CyberKit
tools=kit  bye=quit
>
```

The `>` is the prompt. Type something and press **EXE**.

**To quit:** type `bye`, `quit` or `exit` on its own and press **EXE**. EZBOT says `Bye!` and the program ends.

If EZBOT or a tool ever seems stuck, press **AC/ON** to stop the program.

---

## 3. Typing on the calculator

- **Capital letters are fine.** EZBOT ignores case for commands, so `PORT 22`, `Port 22` and `port 22` all work. The one exception is hashing: `md5 abc` and `md5 ABC` give different hashes, because the text itself changes.
- **Put the value last.** Quick commands take everything after the keyword as the value. `port 22` works, and so does `what is port 22`, but `port 22 please` looks up "22 please" and finds nothing.
- **Leave off the final period.** A trailing `?` or `!` is fine, but `port 22.` sends "22." to the tool.
- **Keep it short.** EZBOT only looks for keywords, so `event 4625` works as well as a full sentence.

---

## 4. Command reference

| Type | What happens |
|---|---|
| `tools` (or `help`, `kit`) | Lists every CyberKit tool and some example commands |
| `open <tool>` | Opens the full version of a tool, for example `open vlsm` |
| `port 22` | Looks up a port number |
| `event 4625` | Looks up a Windows Event ID |
| `subnet 10.0.0.0/22` | Shows subnet details for an address in CIDR form |
| `md5 abc` / `sha1 abc` / `crc abc` | Hashes a piece of text |
| `conv 0xFF` | Converts a number to other bases |
| `sig 89504E47` | Identifies a file type from its magic bytes |
| `actor apt28`, or just `apt28` | Shows a threat actor profile |
| `url paypa1.top` | Checks a link for phishing red flags |
| `quiz` (or `log quiz`) | Starts the SSH log quiz |
| `calc 2*(3+4)` | Does basic math |
| `my name is Sam` | EZBOT remembers your name until you quit |
| `what is my name` | EZBOT tells you the name it saved |
| `bye` / `quit` / `exit` | Ends EZBOT |
| Anything else | A chat reply |

---

## 5. Quick commands

Quick commands give you a one-line answer without opening the full tool. Type the keyword, a space and the value. The keyword can sit anywhere in a sentence, as long as the value comes right after it and ends the sentence.

| Keyword | Value to type | Example | Tool used |
|---|---|---|---|
| `port` | A port number | `port 3389` → `RDP` | ports.py |
| `event` | A Windows Event ID | `event 4625` → `Logon failed` | eventid.py |
| `subnet` | IPv4 address with a /prefix | `subnet 192.168.1.77/26` | subnet.py |
| `md5` | Any text | `md5 password` | hashes.py |
| `sha1` | Any text | `sha1 password` | hashes.py |
| `crc` | Any text | `crc hello` (8 hex digits) | hashes.py |
| `conv` | A number | `conv 255`, `conv 0xFF`, `conv 0b1010`, `conv 0o17` | baseconv.py |
| `sig` | File header bytes in hex | `sig 89504E47` (PNG) | filesig.py |
| `actor` | A threat group name | `actor lazarus` | actors.py |
| `url` | A link or domain | `url paypa1.top` | urlchk.py |

**Number formats for `conv`:** plain numbers are read as decimal. Start with `0x` for hexadecimal, `0b` for binary or `0o` for octal.

**Sentences work too:**

```
> what is port 3389
RDP
> look up event 4625
Logon failed
```

If the signature isn't in the database, `sig` answers `Unknown`.

---

## 6. Opening a full tool

Quick commands cover the most common lookups. For everything else, such as ciphers, CVSS scoring or VLSM, open the full tool:

```
> open cipher
-- cipher (EXE=back)
```

The tool runs exactly as it does from `menu.py`. When you're finished, press **EXE on a blank line** to leave the tool. EZBOT prints `-- back to EZBOT` and you're back at the chat prompt.

**Names you can use with `open`:**

| Short name | Also accepted (file name) | Tool |
|---|---|---|
| `subnet` | | IPv4 subnet calculator |
| `base` | `baseconv` | Number base converter |
| `cipher` | | Caesar, Vigenere, XOR, Atbash and frequency analysis |
| `hash` | `hashes` | MD5, SHA-1, CRC32 |
| `filesig` | | File signature lookup |
| `time` | `timecvt` | Timestamp converter |
| `cvss` | | CVSS v3.1 calculator |
| `entropy` | | Password entropy |
| `ports` | | Port reference and quiz |
| `vlsm` | | VLSM and subnet splitting |
| `base64` | `b64` | Base64 encode and decode |
| `xor` | `xorbrute` | XOR brute force |
| `eventid` | | Windows Event IDs |
| `flash` | | Flashcards |
| `actors` | | Threat actor guide |
| `url` | `urlchk` | Phishing URL checker |
| `quiz` | `logquiz` | SSH log quiz |

Type `tools` at any time to see the short names on screen. If you mistype a name, EZBOT answers `No tool <name>. Type tools`.

---

## 7. Threat actor lookups

You don't need a command for these. Mention a known group anywhere in a message and EZBOT shows its profile from `actors.py`:

```
> tell me about lazarus
> who is scattered spider
> apt29
```

**Names EZBOT recognizes in a sentence:**

- APT28, APT29 (and other `apt2x` names)
- Fancy Bear, Sofacy, Forest Blizzard
- Cozy Bear, Nobelium, Midnight Blizzard
- Lazarus, Hidden Cobra
- Scattered Spider, Octo Tempest
- Volt Typhoon, Salt Typhoon

For any other group in the guide, use `actor <name>` or `open actors`.

---

## 8. Phishing URL check and the SSH log quiz

**URL check:** type `url` and then the link:

```
> url paypa1.top
> url http://secure-login.example.co/verify
```

EZBOT runs the link through `urlchk.py` and lists any red flags it finds. Nothing is ever opened or visited, because the calculator has no network connection.

**SSH log quiz:** type `quiz` or `log quiz`. The quiz opens as a full tool, so press **EXE on a blank line** when you want to return to chat.

---

## 9. Calculator

Type `calc` and then a math expression:

```
> calc 2*(3+4)
2*(3+4) = 14
> calc 2**10
2**10 = 1024
> calc 7/2
7/2 = 3.5
```

You can use digits, `+ - * /`, parentheses, decimal points and spaces. `**` is a power: `2**10` is 2 to the 10th.

Letters or any other symbols get the reply `Numbers only, please.` An expression that can't be worked out, such as `calc 5/0`, gets `Can't solve that.`

---

## 10. Chatting

Anything that isn't a command gets a chat reply. EZBOT reacts to certain words and phrases, and it often turns your own words back into a question:

```
> i feel stressed
Why do you feel stressed?
> long shift, so tired
Get some sleep!
```

**Things EZBOT reacts to:**

| You type something with... | EZBOT... |
|---|---|
| `i am`, `im`, `i feel`, `i want`, `i need` | Asks about what you said, using your own words |
| `because` | Questions your reason |
| `hello`, `hi`, `hey` | Greets you |
| `yes`, `no` | Follows up |
| `school`, `work` | Asks how classes or work are going |
| `tired`, `sad` | Responds with sympathy |
| `joke` | Tells a tech joke |
| `hack`, `cyber` | Points you to the kit and reminds you to only hack what you own |
| `you` | Steers the conversation back to you |

If nothing matches, EZBOT picks a general reply such as `Tell me more.` or `Go on.` Each rule has two or more replies and EZBOT picks one at random, so the same message can get different answers. The replies in these examples are one possibility.

When a message matches more than one rule, the phrase rules (`i am`, `i feel` and so on) win over single words. `i feel tired` gets `Why do you feel tired?`, not the `tired` reply.

**Your name:** start a message with `my name is`, for example `my name is Sam`. EZBOT replies `Nice to meet you, Sam!`. Later, ask `what is my name`. EZBOT forgets the name when you quit.

---

## 11. How EZBOT reads your input

EZBOT checks every message in this order and stops at the first match:

1. `bye`, `quit` or `exit` ends the program.
2. `tools`, `help` or `kit` shows the tool list.
3. `open <tool>` opens a tool.
4. `quiz` or `log quiz` opens the SSH log quiz.
5. A quick-command keyword followed by a value (`port`, `event`, `subnet`, `md5`, `sha1`, `crc`, `conv`, `sig`, `actor`, `url`).
6. A known threat actor name.
7. `my name is ...` or a question about your name.
8. `calc ...`.
9. Chat patterns.
10. A general reply.

**Why this matters:** quick commands come before chat. A message like `my event was fun` gets treated as an Event ID lookup for "was fun" instead of a chat message. If you want to chat, avoid putting a command keyword in front of other words.

**Memory:** EZBOT loads each tool only while it's in use and unloads it afterward. That's how all the tools fit alongside the chatbot in the calculator's small Python memory.

---

## 12. Messages and troubleshooting

| Message or problem | Cause | Fix |
|---|---|---|
| `Can't load <name>.py` | That tool file isn't next to `EZBOT.py` | Copy the file into the same folder (see [Installing](#1-installing)) |
| `No tool <name>. Type tools` | The name after `open` isn't recognized | Type `tools` and use a name from the list |
| `Err: ...` | The tool couldn't handle the value | Check the format, for example `subnet 10.0.0.0/22` needs the `/prefix` |
| `Unknown` after `sig` | That signature isn't in the database | Check the hex digits, or use `open filesig` |
| `Numbers only, please.` | `calc` got letters or other symbols | Use only digits, `+ - * / ( ) .` and spaces |
| `Can't solve that.` | The math can't be done, for example dividing by zero | Check the expression |
| A lookup returns nothing useful | Extra words or a period after the value | Put the value last, with no period |
| A chat message triggered a tool | It contained a command keyword | Reword it (see [section 11](#11-how-ezbot-reads-your-input)) |
| EZBOT seems frozen | A tool is waiting for input, or the program hung | Press EXE on a blank line, or press **AC/ON** to stop |
| `EZBOT.py` isn't in the file list | The file isn't on the calculator, or it's in a subfolder | Copy it to the root storage folder |

---

## 13. Example session

```
EZBOT v3 + CyberKit
tools=kit  bye=quit
> my name is Sam
Nice to meet you, Sam!
> what is port 3389
RDP
> event 4625
Logon failed
> subnet 192.168.1.77/26
Net  192.168.1.64/26
...
> tell me about lazarus
(threat actor profile)
> url paypa1.top
(phishing red flags)
> calc 2**8
2**8 = 256
> open cipher
-- cipher (EXE=back)
(cipher tool runs; EXE on a blank line to leave)
-- back to EZBOT
> i want a new laptop
Why do you want a new laptop?
> bye
Bye!
```
