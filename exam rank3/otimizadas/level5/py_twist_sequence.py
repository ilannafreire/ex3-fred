def twist_sequence(arr: list[int], k: int) -> list[int]:
    if not arr:
        return []
    k %= len(arr)
    return arr[len(arr) - k:] + arr[:len(arr) - k]
