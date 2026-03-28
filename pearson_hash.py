#!/usr/bin/env python3
"""pearson_hash - Pearson hashing algorithm."""
import argparse, random

TABLE = list(range(256))
random.Random(42).shuffle(TABLE)

def pearson(data: bytes, size: int = 1) -> int:
    result = 0
    for s in range(size):
        h = TABLE[(data[0] + s) % 256] if data else 0
        for byte in data[1:]:
            h = TABLE[h ^ byte]
        result = (result << 8) | h
    return result

def main():
    p = argparse.ArgumentParser(description="Pearson hash")
    p.add_argument("input", nargs="?")
    p.add_argument("-s", "--string")
    p.add_argument("-b", "--bytes", type=int, default=1, help="Hash size in bytes")
    args = p.parse_args()
    if args.string: data = args.string.encode()
    elif args.input: data = open(args.input, "rb").read()
    else: import sys; data = sys.stdin.buffer.read()
    h = pearson(data, args.bytes)
    print(f"0x{h:0{args.bytes*2}X}")

if __name__ == "__main__":
    main()
