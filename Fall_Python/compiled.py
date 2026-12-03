"""
Falling sand chip.

DOES NOT WORK BTW
Attempted xpansion of fallingsand.py by hand.
"""

# Gates
Or = lambda a, b: a or b
And = lambda a, b: a and b
Not = lambda a: not a

# Definitions
def fallingSand(i):
    i0, i1, i2, i3, i4, i5, i6, i7 = i

    # Pass 1
    # Stay
    s0 = True
    s1 = i0
    s2 = And(s1, i1)
    s3 = And(s2, i2)
    s4 = And(s3, i3)
    s5 = And(s4, i4)
    s6 = And(s5, i5)
    s7 = And(s6, i6)

    # Staying
    y0 = And(i0, s0)
    y1 = And(i1, s1)
    y2 = And(i2, s2)
    y3 = And(i3, s3)
    y4 = And(i4, s4)
    y5 = And(i5, s5)
    y6 = And(i6, s6)
    y7 = And(i7, s7)

    # Shifting
    z0 = And(Not(i1), s1)
    z1 = And(Not(i2), s2)
    z2 = And(Not(i3), s3)
    z3 = And(Not(i4), s4)
    z4 = And(Not(i5), s5)
    z5 = And(Not(i6), s6)
    z6 = And(Not(i7), s7)
    z7 = False
    
    # Result of this pass
    i0 = Or(y0, z0)
    i1 = Or(y1, z1)
    i2 = Or(y2, z2)
    i3 = Or(y3, z3)
    i4 = Or(y4, z4)
    i5 = Or(y5, z5)
    i6 = Or(y6, z6)
    i7 = Or(y7, z7)

    # Pass 2
    # Stay
    s0 = True
    s1 = i0
    s2 = And(s1, i1)
    s3 = And(s2, i2)
    s4 = And(s3, i3)
    s5 = And(s4, i4)
    s6 = And(s5, i5)
    s7 = And(s6, i6)

    # Staying
    y0 = And(i0, s0)
    y1 = And(i1, s1)
    y2 = And(i2, s2)
    y3 = And(i3, s3)
    y4 = And(i4, s4)
    y5 = And(i5, s5)
    y6 = And(i6, s6)
    y7 = And(i7, s7)

    # Shifting
    z0 = And(Not(i1), s1)
    z1 = And(Not(i2), s2)
    z2 = And(Not(i3), s3)
    z3 = And(Not(i4), s4)
    z4 = And(Not(i5), s5)
    z5 = And(Not(i6), s6)
    z6 = And(Not(i7), s7)
    z7 = False
    
    # Result of this pass
    i0 = Or(y0, z0)
    i1 = Or(y1, z1)
    i2 = Or(y2, z2)
    i3 = Or(y3, z3)
    i4 = Or(y4, z4)
    i5 = Or(y5, z5)
    i6 = Or(y6, z6)
    i7 = Or(y7, z7)

    # Pass 3
    # Stay
    s0 = True
    s1 = i0
    s2 = And(s1, i1)
    s3 = And(s2, i2)
    s4 = And(s3, i3)
    s5 = And(s4, i4)
    s6 = And(s5, i5)
    s7 = And(s6, i6)

    # Staying
    y0 = And(i0, s0)
    y1 = And(i1, s1)
    y2 = And(i2, s2)
    y3 = And(i3, s3)
    y4 = And(i4, s4)
    y5 = And(i5, s5)
    y6 = And(i6, s6)
    y7 = And(i7, s7)

    # Shifting
    z0 = And(Not(i1), s1)
    z1 = And(Not(i2), s2)
    z2 = And(Not(i3), s3)
    z3 = And(Not(i4), s4)
    z4 = And(Not(i5), s5)
    z5 = And(Not(i6), s6)
    z6 = And(Not(i7), s7)
    z7 = False
    
    # Result of this pass
    i0 = Or(y0, z0)
    i1 = Or(y1, z1)
    i2 = Or(y2, z2)
    i3 = Or(y3, z3)
    i4 = Or(y4, z4)
    i5 = Or(y5, z5)
    i6 = Or(y6, z6)
    i7 = Or(y7, z7)

    # Pass 4
    # Stay
    s0 = True
    s1 = i0
    s2 = And(s1, i1)
    s3 = And(s2, i2)
    s4 = And(s3, i3)
    s5 = And(s4, i4)
    s6 = And(s5, i5)
    s7 = And(s6, i6)

    # Staying
    y0 = And(i0, s0)
    y1 = And(i1, s1)
    y2 = And(i2, s2)
    y3 = And(i3, s3)
    y4 = And(i4, s4)
    y5 = And(i5, s5)
    y6 = And(i6, s6)
    y7 = And(i7, s7)

    # Shifting
    z0 = And(Not(i1), s1)
    z1 = And(Not(i2), s2)
    z2 = And(Not(i3), s3)
    z3 = And(Not(i4), s4)
    z4 = And(Not(i5), s5)
    z5 = And(Not(i6), s6)
    z6 = And(Not(i7), s7)
    z7 = False
    
    # Result of this pass
    i0 = Or(y0, z0)
    i1 = Or(y1, z1)
    i2 = Or(y2, z2)
    i3 = Or(y3, z3)
    i4 = Or(y4, z4)
    i5 = Or(y5, z5)
    i6 = Or(y6, z6)
    i7 = Or(y7, z7)

    # Pass 5
    # Stay
    s0 = True
    s1 = i0
    s2 = And(s1, i1)
    s3 = And(s2, i2)
    s4 = And(s3, i3)
    s5 = And(s4, i4)
    s6 = And(s5, i5)
    s7 = And(s6, i6)

    # Staying
    y0 = And(i0, s0)
    y1 = And(i1, s1)
    y2 = And(i2, s2)
    y3 = And(i3, s3)
    y4 = And(i4, s4)
    y5 = And(i5, s5)
    y6 = And(i6, s6)
    y7 = And(i7, s7)

    # Shifting
    z0 = And(Not(i1), s1)
    z1 = And(Not(i2), s2)
    z2 = And(Not(i3), s3)
    z3 = And(Not(i4), s4)
    z4 = And(Not(i5), s5)
    z5 = And(Not(i6), s6)
    z6 = And(Not(i7), s7)
    z7 = False
    
    # Result of this pass
    i0 = Or(y0, z0)
    i1 = Or(y1, z1)
    i2 = Or(y2, z2)
    i3 = Or(y3, z3)
    i4 = Or(y4, z4)
    i5 = Or(y5, z5)
    i6 = Or(y6, z6)
    i7 = Or(y7, z7)

    # Pass 6
    # Stay
    s0 = True
    s1 = i0
    s2 = And(s1, i1)
    s3 = And(s2, i2)
    s4 = And(s3, i3)
    s5 = And(s4, i4)
    s6 = And(s5, i5)
    s7 = And(s6, i6)

    # Staying
    y0 = And(i0, s0)
    y1 = And(i1, s1)
    y2 = And(i2, s2)
    y3 = And(i3, s3)
    y4 = And(i4, s4)
    y5 = And(i5, s5)
    y6 = And(i6, s6)
    y7 = And(i7, s7)

    # Shifting
    z0 = And(Not(i1), s1)
    z1 = And(Not(i2), s2)
    z2 = And(Not(i3), s3)
    z3 = And(Not(i4), s4)
    z4 = And(Not(i5), s5)
    z5 = And(Not(i6), s6)
    z6 = And(Not(i7), s7)
    z7 = False
    
    # Result of this pass
    i0 = Or(y0, z0)
    i1 = Or(y1, z1)
    i2 = Or(y2, z2)
    i3 = Or(y3, z3)
    i4 = Or(y4, z4)
    i5 = Or(y5, z5)
    i6 = Or(y6, z6)
    i7 = Or(y7, z7)

    # Pass 7
    # Stay
    s0 = True
    s1 = i0
    s2 = And(s1, i1)
    s3 = And(s2, i2)
    s4 = And(s3, i3)
    s5 = And(s4, i4)
    s6 = And(s5, i5)
    s7 = And(s6, i6)

    # Staying
    y0 = And(i0, s0)
    y1 = And(i1, s1)
    y2 = And(i2, s2)
    y3 = And(i3, s3)
    y4 = And(i4, s4)
    y5 = And(i5, s5)
    y6 = And(i6, s6)
    y7 = And(i7, s7)

    # Shifting
    z0 = And(Not(i1), s1)
    z1 = And(Not(i2), s2)
    z2 = And(Not(i3), s3)
    z3 = And(Not(i4), s4)
    z4 = And(Not(i5), s5)
    z5 = And(Not(i6), s6)
    z6 = And(Not(i7), s7)
    z7 = False
    
    # Result of this pass
    i0 = Or(y0, z0)
    i1 = Or(y1, z1)
    i2 = Or(y2, z2)
    i3 = Or(y3, z3)
    i4 = Or(y4, z4)
    i5 = Or(y5, z5)
    i6 = Or(y6, z6)
    i7 = Or(y7, z7)

    return i0, i1, i2, i3, i4, i5, i6, i7