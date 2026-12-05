def shadow_merge(list1: list[int], list2: list[int]) -> list[int]:
    i = j = 0
    out = []
    while i < len(list1) and j < len(list2):
        if list1[i] <= list2[j]:
            out.append(list1[i])
            i += 1
        else:
            out.append(list2[j])
            j += 1
    return out + list1[i:] + list2[j:]
