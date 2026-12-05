"""
Rank 03 · Level 2 · py_echo_validator.py
Assignment: palindrome using alphabetic characters only; ignore spaces and case.
Signature:  def echo_validator(text: str) -> bool:

MEMORY: letters-only + lowercase, then s == s[::-1]; empty ⇒ False.
"""


def echo_validator(text: str) -> bool:
    s = "".join(c.lower() for c in text if c.isalpha())
    return bool(s) and s == s[::-1]


if __name__ == "__main__":
    assert echo_validator("racecar") is True
    assert echo_validator("A man a plan a canal Panama") is True
    assert echo_validator("race a car") is False
    assert echo_validator("Was it a car or a cat I saw") is True
    assert echo_validator("hello") is False
    assert echo_validator("Madam Im Adam") is True
    assert echo_validator("madam") is True
    assert echo_validator("Able was I ere I saw Elba") is True
    assert echo_validator("") is False
    print("py_echo_validator: all examples OK")


def echo_validator(text:str) -> bool:
    s = "".join(c.lower() for c in text if c.isalpha())
    return bool(s) and s == s[::-1]