"""
Falling sand chip.
"""

# Gates
Or = lambda a, b: a or b
And = lambda a, b: a and b
Not = lambda a: not a

# Definitions
def stay(sand: list[8]) -> list[8]:
    """
    A block falls iff there is air below it.

    stay = 
    | 0 for all blocks above lowest air
    | 1 for all other blocks
    """
    stay_0 = True
    stay_1 = sand[0]
    stay_2 = And(stay_1, sand[1])
    stay_3 = And(stay_2, sand[2])
    stay_4 = And(stay_3, sand[3])
    stay_5 = And(stay_4, sand[4])
    stay_6 = And(stay_5, sand[5])
    stay_7 = And(stay_6, sand[6])
    return [stay_0, stay_1, stay_2, stay_3, stay_4, stay_5, stay_6, stay_7]

MultiAnd = lambda A, B: [a and b for a, b in zip(A, B)]
MultiNot = lambda A: [not a for a in A]
MultiOr = lambda A, B: [a or b for a, b in zip(A, B)]

def shift(sand: list[8], stay: list[8]) -> list[8]:
    """
    Make all blocks with stay = 0 overwrite the block below and set its 
    current state to 0.

    Assume that for some i, stay[0,i] = 1 and stay[i+1, 7] = 0 and stay[i] = 0 (lowest air)
    OR stay[0, 7] = 1
    """
    staying = MultiAnd(sand, stay)
    shifting = MultiAnd(sand, MultiNot(stay))
    shifting = shifting[1:] + [False]
    return MultiOr(staying, shifting)

def sandFall(sand: list[8]) -> list[8]:
    """
    Treats the input as a column of sand & air blocks, applies the effect of gravity to make
    free-falling blocks fall one block down.
    Eg:

    7 X
    6 X     X
    5 X     X
    4       X
    3 X -->   
    2 X     X 
    1       X
    0 X     X
    ---------
    True for sand present, False for air present
    """
    return shift(sand, stay(sand))


def fallingSand(sand: list[8]) -> list[8]:
    """
    Treats the input as a column of sand & air blocks, applies the effect of gravity. 
    Eg:

    7 X
    6 X
    5 X     X
    4       X
    3 X --> X 
    2 X     X 
    1       X
    0 X     X
    ---------
    True for sand present, False for air present
    """
    # 7 iterations as a block can fall at most 7 blocks down.
    sand = sandFall(sand)
    sand = sandFall(sand)
    sand = sandFall(sand)
    sand = sandFall(sand)
    sand = sandFall(sand)
    sand = sandFall(sand)
    sand = sandFall(sand)
    return sand
