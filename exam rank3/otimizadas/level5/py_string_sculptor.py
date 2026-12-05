def string_sculptor(text: str) -> str:
    out = ""
    n = 0
    for c in text:
        if c.isalpha():
            out += c.upper() if n % 2 else c.lower()
            n += 1
        else:
            out += c
    return out
