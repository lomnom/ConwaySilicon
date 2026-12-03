import cocotb
from cocotb.triggers import Timer, RisingEdge
from cocotb.clock import Clock

@cocotb.test()
async def test_chip(chip):
    """
    Test the conway's game of life chip.
    """
    print()
    print("Test start:3", "-"*60)

    print("Hi! The chip is", chip)
    
    print("Test end", "-"*60)
    print()