def anagram(s1: str, s2: str) -> bool:
    counts = {}
    for s, sign in ((s1, 1), (s2, -1)):
        for c in s.lower():
            if c != " ":
                counts[c] = counts.get(c, 0) + sign
    return all(n == 0 for n in counts.values())
