def cryptic_sorter(strings: list[str]) -> list[str]:
    def key(s):
        return (len(s), s.lower(), sum(c in "aeiouAEIOU" for c in s))

    out = []
    for s in strings:
        i = len(out)
        while i and key(out[i - 1]) > key(s):
            i -= 1
        out.insert(i, s)
    return out
