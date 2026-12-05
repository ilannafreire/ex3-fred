def hidenp(small: str, big: str) -> bool:
    j = 0
    for c in big:
        if j < len(small) and c == small[j]:
            j += 1
    return j == len(small)
