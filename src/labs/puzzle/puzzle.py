"""A Cicada-style multi-layer puzzle (synthetic, self-contained).

Three veils hide the flag: base64, then ROT13, then an XOR whose key you must infer
from a riddle. Everything is reversible and local; there is no OSINT against real
people or sites. Solve it offline and submit the flag.

  python puzzle.py --show                 # print the intro and the first layer
  python puzzle.py --answer "SYNTHETIC{...}"  # check your flag
  python puzzle.py --peek                 # reveal the base64 layer only (a nudge)

Exit 0 = correct flag, 1 = not.
"""

import argparse
import base64
import sys

FLAG = "SYNTHETIC{the_obscure_path_rewards_the_patient}"
XOR_KEY = b"cicada"  # the six-letter insect that sings after seventeen years

INTRO = (
    "Welcome, seeker. Three veils cover the truth.\n"
    "  1. the alphabet of machines (base64)\n"
    "  2. a wheel that turns by thirteen (ROT13)\n"
    "  3. a cipher whose key is the six-letter insect that sings after seventeen years"
)


def caesar(text, shift):
    out = []
    for ch in text:
        if "a" <= ch <= "z":
            out.append(chr((ord(ch) - 97 + shift) % 26 + 97))
        elif "A" <= ch <= "Z":
            out.append(chr((ord(ch) - 65 + shift) % 26 + 65))
        else:
            out.append(ch)
    return "".join(out)


def xor_bytes(data, key):
    return bytes(b ^ key[i % len(key)] for i, b in enumerate(data))


def inner_message():
    """Layer-2 plaintext: the hex of the XOR-ciphered flag plus the key riddle."""
    cipher_hex = xor_bytes(FLAG.encode(), XOR_KEY).hex()
    return (f"HEX:{cipher_hex} "
            "KEY:the six-letter insect that sings after seventeen years, lowercase. "
            "XOR the bytes of HEX with it to reveal the flag.")


def first_layer():
    """What --show gives the solver: base64(ROT13(inner_message))."""
    return base64.b64encode(caesar(inner_message(), 13).encode()).decode()


def solve(blob):
    """Reference solver, used by the self-check: blob -> flag."""
    rot = base64.b64decode(blob).decode()
    message = caesar(rot, 13)  # ROT13 is its own inverse
    hex_part = message.split("HEX:", 1)[1].split(" ", 1)[0]
    return xor_bytes(bytes.fromhex(hex_part), XOR_KEY).decode()


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--show", action="store_true")
    parser.add_argument("--peek", action="store_true")
    parser.add_argument("--answer")
    args = parser.parse_args()
    if args.answer:
        ok = args.answer.strip() == FLAG
        print("PASS" if ok else "FAIL")
        sys.exit(0 if ok else 1)
    print(INTRO)
    if args.show or args.peek:
        print("\nLAYER 1 (base64):\n" + first_layer())


if __name__ == "__main__":
    main()
