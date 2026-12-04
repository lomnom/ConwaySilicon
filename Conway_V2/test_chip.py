import cocotb
from cocotb.triggers import Timer, RisingEdge
from cocotb.clock import Clock

# NOTE: This environment is realistic in not having truly simultaneous
# value changes inputs, thus latches need to be set in multiple stages 
# to guarantee the same result no matter what order the assigns 
# happen within a stage.

async def read_square(chip, N: int = 8) -> list[list[int]]:
    """Over N*N ns, read the entire square[x][y]."""
    assert chip.open.value == 1
    result = []
    for x in range(N):
        column = []
        for y in range(N):
            # column.append(await read_value(chip, x, y))
            chip.x_select.value = 1 << x
            chip.y_select.value = 1 << y
            await Timer(1, unit="ns")
            column.append(chip.state_output.value)
        result.append(column)
    return result

async def write_square(chip, square: list[list[int]], N: int = 8):
    """Over N*N*3 + 1 ns, write the entire square[x][y]."""
    assert chip.open.value == 1
    for x in range(N):
        for y in range(N):
            chip.write_enable.value = 0
            await Timer(1, unit="ns")
            chip.x_select.value = 1 << x
            chip.y_select.value = 1 << y
            chip.to_write.value = square[x][y]
            await Timer(1, unit="ns")
            chip.write_enable.value = 1
            await Timer(1, unit="ns")

    chip.write_enable.value = 0
    await Timer(1, unit="ns")

def display_square(square: list[list[int]], N: int = 8):
    """Display the given square."""
    BORDER = '░░'
    FULL = '██'
    EMPTY = '  '
    print(BORDER * (N+2))
    for y in range(N):
        row = BORDER
        for x in range(N):
            row += FULL if square[x][y] else EMPTY
        row += BORDER
        print(row)
    print(BORDER * (N+2))

def input_square(N: int = 8) -> list[list[int]]:
    """Take user input for a square."""
    square = []
    print("Enter . for dead and x for alive")
    for row in range(N):
        entry = input(f"Enter row #{row} > ")
        square.append(entry)
    
    result = []
    for x in range(N):
        column = []
        for y in range(N):
            column.append(1 if square[y][x] == 'x' else 0)
        result.append(column)
    
    return result

states = {
    0b00001: "reset",
    0b00010: "prefresh",
    0b00100: "fresh",
    0b01000: "neighbour",
    0b10000: "commit"
}

@cocotb.test()
async def test_chip(chip):
    """
    Test the conway's game of life chip.
    """
    print()
    print("Test start:3", "-"*60)
    print("Hi! The chip is", chip)

    # Clock with period 2000ns.
    clock = Clock(chip.clock, 8, unit="ns")
    cocotb.start_soon(clock.start())

    # Wait till 1ns after the first rising edge
    await RisingEdge(chip.clock)
    await Timer(1, unit="ns")

    # Schedule a reset for the next clock phase & initialise inputs.
    chip.reset.value = 1
    chip.x_select.value = 0
    chip.y_select.value = 0
    chip.write_enable.value = 0
    chip.to_write.value = 0
    chip.pause.value = 1 

    await Timer(1, unit="ns")

    chip.reset.value = 0

    await Timer(1, unit="ns")

    # Allow the reset to occur over the next phase.
    await RisingEdge(chip.clock)
    await RisingEdge(chip.clock)

    # We are now right at the rising edge of first S_FRESH. Wait one more ns.
    await Timer(1, unit="ns")

    print("We are 1ns after the rising edge of the first S_FRESH. Enter your square to be written.")
    square = input_square()
    print("The following square will be written:")
    display_square(square)
    await write_square(chip, square)
    print()

    print("Square has been written. Reading it out...")
    square = await read_square(chip)
    print("Readout: ")
    display_square(square)

    print("Unpausing chip.")
    chip.pause.value = 0

    # for i in range(1000):
    #     await RisingEdge(chip.clock)
    #     print(f"Chip state is {states[int(chip.state_after.value)]}, x = {chip.ptr_x.value}, y = {chip.ptr_y.value}, neighbour = {int(chip.neighbour.value)}")
    # return

    # Simulating four generations
    print("Simulating some generations (reaching fresh means one generation is complete.)")
    
    for i in range(32):
        await RisingEdge(chip.open)

        chip.pause.value = 1
        square = await read_square(chip)
        await Timer(1, unit="ns")
        chip.pause.value = 0

        print(f"Readout of generation #{i+1}: ")
        display_square(square)

    print("Test end", "-"*60)
    print()