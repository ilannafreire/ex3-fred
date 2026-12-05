def number_base_converter(number: str, from_base: int, to_base: int) -> str:
    D = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    if not (2 <= from_base <= 36 and 2 <= to_base <= 36) or not number:
        return "ERROR"
    n = 0
    for c in number.upper():
        v = D.find(c)
        if v < 0 or v >= from_base:
            return "ERROR"
        n = n * from_base + v
    out = ""
    while n:
        n, r = divmod(n, to_base)
        out = D[r] + out
    return out or "0"
