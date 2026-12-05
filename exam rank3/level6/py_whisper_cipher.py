"""
Rank 03 · Level 6 · py_whisper_cipher.py
Assignment: Caesar cipher — shift letters by `shift` (negative = left), keep case;
           non-alphabetic characters stay unchanged.
Signature:  def whisper_cipher(text: str, shift: int) -> str:

MEMORY: base = ord('a') or ord('A'); chr((ord(c) - base + shift) % 26 + base).
"""


def whisper_cipher(text: str, shift: int) -> str:
    out = []
    for c in text:
        if c.isalpha():
            base = ord("a") if c.islower() else ord("A")
            out.append(chr((ord(c) - base + shift) % 26 + base))
        else:
            out.append(c)
    return "".join(out)


if __name__ == "__main__":
    assert whisper_cipher("hello", 3) == "khoor"
    assert whisper_cipher("Hello World!", 1) == "Ifmmp Xpsme!"
    assert whisper_cipher("xyz", 3) == "abc"
    assert whisper_cipher("ABC123def", 5) == "FGH123ijk"
    assert whisper_cipher("", 10) == ""
    assert whisper_cipher("abc", -3) == "xyz"
    print("py_whisper_cipher: all examples OK")
