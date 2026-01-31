def ft_seed_inventory(seed_type: str, quantity: int, unit: str):
    type = seed_type.capitalize()
    if unit == "area":
        print(type, "seeds: covers", quantity, "square meters")
    elif unit == "grams":
        print(type, "seeds:", quantity, "grams total")
    elif unit == "packets":
        print(type, "seeds:", quantity, "packets available")
    else:
        print("Unknown unit type")
