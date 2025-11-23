from hashlib import sha256, sha512
from termcolor import colored

def encrypt(word, hash_type):
    return (sha256(word).hexdigest() if hash_type == '1' 
            else sha512(word).hexdigest())

hash_type = input("Please type hash type (1 for sha256, 2 for sha512): ")
hash_input = input('Enter your hash: ')

if hash_type not in ['1', '2']:
    print("Invalid hash type selected.")
else:
    with open('/usr/share/wordlists/rockyou.txt', 'rb') as words:
        for item in words:
            item = item.strip()
            if hash_input == encrypt(item, hash_type):
                print(f'Found: {colored(item.decode('utf-8'), 'red')} ==> {hash_input}')
                break
        else:
            print("Hash word is not found in the file.")
