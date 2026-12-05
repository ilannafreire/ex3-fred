def inter(s1: str, s2: str) -> str:
    out = ""
    for c in s1:
        if c in s2 and c not in out:
            out += c
    return out
