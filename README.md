# Hash Cracker

[![Python](https://img.shields.io/badge/python-3.8+-blue)](https://www.python.org/) 
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A simple Python command-line tool to **crack SHA-256 and SHA-512 hashes** using a wordlist.  
The tool compares a target hash against a wordlist (`rockyou.txt`) and outputs the original word if found.

---

## Features

- Supports **SHA-256** and **SHA-512** hash types.
- Uses a wordlist for brute-force hash cracking.
- Highlights the found word in the terminal using `termcolor`.
- Simple and easy-to-use command-line interface.

---

## Requirements

- Python 3.8+  
- [termcolor](https://pypi.org/project/termcolor/) (`pip install termcolor`)  
- `rockyou.txt` wordlist (commonly found in `/usr/share/wordlists/rockyou.txt` on Kali Linux)

---

## Installation

Clone this repository:

```bash
git clone https://github.com/yourusername/hash-cracker.git
cd hash-cracker
```

---

## (Optional) Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate   # Linux / macOS
.venv\Scripts\activate      # Windows
pip install termcolor
```
Make sure you have the **rockyou.txt** wordlist, or modify the path in the script.

---

## Usage 

```python
python3 hash_cracker.py
```
---

## Example

```bash
Please type hash type (1 for sha256, 2 for sha512): 1
Enter your hash: 5e884898da28047151d0e56f8dc6292773603d0d6aabbdd
Found: password ==> 5e884898da28047151d0e56f8dc6292773603d0d6aabbdd
```
