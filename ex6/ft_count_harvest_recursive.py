def ft_count_harvest_recursive(n=1, total=None):
    if total is None:
        total = int(input("Days until harvest: "))
    if n > total:
        print("Harvest time!")
        return
    print("Day", n)
    ft_count_harvest_recursive(n + 1, total)
