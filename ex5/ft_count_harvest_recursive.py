def ft_count_harvest_recursive(num=int(input("Days until harvest: "
                                             )), count=1):
    if num == 0:
        print("Harvest time!")
        return
    print("Day", count)
    return ft_count_harvest_recursive(num - 1, count + 1)
