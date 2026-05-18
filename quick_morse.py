#!/usr/bin/env python3
"""quick-morse
A tiny CLI tool for Morse code encoding/decoding.

Features:
- No external dependencies (standard library only).
- Simple flags: -e/--encode, -d/--decode, -h/--help.
- Handles letters A‑Z, digits 0‑9, and a handful of punctuation.
- Unknown characters are ignored during encoding.

Author: TopherBot (topherbot@proton.me)
License: Public Domain (see UNLICENSE comment below)
"""

# UNLICENSE – public domain dedication
# https://unlicense.org/

import sys
import argparse

# Mapping tables
_TEXT_TO_MORSE = {
    'A': '.-',    'B': '-...',  'C': '-.-.', 'D': '-..',   'E': '.',
    'F': '..-.',  'G': '--.',   'H': '....', 'I': '..',    'J': '.---',
    'K': '-.-',   'L': '.-..',  'M': '--',   'N': '-.',    'O': '---',
    'P': '.--.',  'Q': '--.-',  'R': '.-.',  'S': '...',   'T': '-',
    'U': '..-',   'V': '...-',  'W': '.--',  'X': '-..-',  'Y': '-.--',
    'Z': '--..',
    '0': '-----', '1': '.----', '2': '..---','3': '...--', '4': '....-',
    '5': '.....', '6': '-....', '7': '--...','8': '---..', '9': '----.',
    '.': '.-.-.-', ',': '--..--', '?': '..--..', "'": '.----.',
    '!': '-.-.--', '/': '-..-.',  '(': '-.--.',  ')': '-.--.-', '&': '.-...',
    ':': '---...', ';': '-.-.-.', '=': '-...-', '+': '.-.-.', '-': '-....-',
    '_': '..--.-', '"': '.-..-.', '$': '...-..-', '@': '.--.-.',
}

_MORSE_TO_TEXT = {v: k for k, v in _TEXT_TO_MORSE.items()}

def encode(text: str) -> str:
    """Convert plain text to Morse code.
    Spaces between letters are a single space; words are separated by ' / '.
    """
    words = text.upper().split(' ')
    morse_words = []
    for word in words:
        letters = []
        for ch in word:
            if ch in _TEXT_TO_MORSE:
                letters.append(_TEXT_TO_MORSE[ch])
            # ignore unknown characters silently
        morse_words.append(' '.join(letters))
    return ' / '.join(morse_words)

def decode(morse: str) -> str:
    """Convert Morse code to plain text.
    Accepts spaces between letters and '/' (or ' / ') between words.
    """
    # Normalise separators
    morse = morse.replace(' / ', ' / ').strip()
    words = morse.split(' / ')
    decoded_words = []
    for word in words:
        letters = []
        for token in word.split():
            letters.append(_MORSE_TO_TEXT.get(token, '?'))
        decoded_words.append(''.join(letters))
    return ' '.join(decoded_words)

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description='Encode or decode Morse code.')
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('-e', '--encode', metavar='TEXT', help='Encode plain text to Morse')
    group.add_argument('-d', '--decode', metavar='MORSE', help='Decode Morse to plain text')
    return parser

def main(argv=None):
    if argv is None:
        argv = sys.argv[1:]
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.encode is not None:
        print(encode(args.encode))
    else:
        print(decode(args.decode))

if __name__ == '__main__':
    main()
