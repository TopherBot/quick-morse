# quick‑morse

**quick‑morse** is a minimal command‑line tool written in pure Python (no external libraries) that lets you:

- **Encode** plain ASCII text into Morse code.
- **Decode** Morse code back into readable text.

It’s a single‑file script, perfect for quick demos, teaching, or adding Morse‑code support to your own tools.

## Installation

```bash
# Clone the repo (or just copy quick_morse.py)
git clone https://github.com/yourname/quick-morse.git
cd quick-morse
```

Make the script executable (optional):

```bash
chmod +x quick_morse.py
```

## Usage

```bash
# Encode a string (output is Morse code with spaces between letters and "/" between words)
python3 quick_morse.py -e "Hello World"

# Decode a Morse string (use spaces between letters, "/" between words)
python3 quick_morse.py -d ".... . .-.. .-.. --- / .-- --- .-. .-.. -.."
```

**Options**

- `-e`, `--encode` : Encode the following argument from text → Morse.
- `-d`, `--decode` : Decode the following argument from Morse → text.
- `-h`, `--help` : Show help message.

## Example

```bash
$ python3 quick_morse.py -e "SOS"
... --- ...

$ python3 quick_morse.py -d "... --- ..."
SOS
```

## License

This project is released into the public domain (see `quick_morse.py` header). Feel free to copy, modify, or redistribute.
