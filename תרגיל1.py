def th_biggest(list1: list[int], n: int) -> int:
    list2 = sorted(set(list1))
    return list2[-n]

print(th_biggest([88, 100, 90, 95, 95, 97, 97, 99, 97, 99], 4))