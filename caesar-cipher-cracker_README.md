# Caesar Cipher Cracker

A brute-force cracking tool that breaks Caesar-cipher ciphertext **without
knowing the key**, by trying all possible shifts and surfacing the readable
plaintext.

## What it does

- Takes Caesar-encrypted ciphertext as input
- Brute-forces all 25 possible shift values
- Outputs every candidate decryption so the correct plaintext can be identified

## Why I built it

The companion to my
[caesar-cipher](https://github.com/ssan9876/caesar-cipher) project. Where that
one encrypts, this one attacks — demonstrating basic cryptanalysis and why a
keyspace of only 25 makes the cipher insecure. This encrypt-then-break pairing
mirrors how security work combines building and breaking.

## Usage

```bash
python caesar_cipher_cracker.py
```

## What I learned

Brute-force attack logic, keyspace size as a security property, and the core
cryptanalysis principle that a cipher is only as strong as the effort required
to exhaust its keys.
