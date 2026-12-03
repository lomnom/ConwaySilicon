"""
Interface to interact with falling sand chip.
"""

import fallingsand as chips
# import compiled as chips

def inputSand() -> list[8]:
    """Take in configuration of 8 sand/air blocks"""
    result = None
    while not result:
        entry = input("Enter blocks (x = sand, space = air) > ")
        if len(entry) > 8:
            print("Enter at most 8 blocks.")
        elif set(entry) - {'x', ' '}:
            print("Only x and space are allowed.")
        else:
            entry = entry.ljust(8)
            result = [block == 'x' for block in entry]
    
    return result

def fall(sand: list[8]):
    """Print to console the result of a sand fall."""
    initial = sand[:]
    fallen = chips.fallingSand(sand)

    for i in reversed(range(8)):
        print(
            i, 
            'X' if initial[i] else ' ',
            "-->" if i == 3 else "   ",
            'X' if fallen[i] else ' '
        )
    print("---------")

while True:
    fall(inputSand())