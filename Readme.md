# ConwaySilicon
An implementation of Conway's Game of Life in RTL verilog. The end goal is to tape it out as a chip on TinyTapeout. 

Iterations:
1. `Cell_Gates`: Python implementation of a neighbour counter in logic gates.
2. `Fall_V1`: Translation of Cell_Gates to gate-level verilog
3. `Fall_V2`: Alternative implementation of neighbour counter
4. `Conway_V1`: Concurrent implementation of 8x8 grid in RTL verilog. Uses too many gates to fit on a tiny tapeout tile unfortunately.
5. `Conway_V2`: Cursed sequential iteration of an 8x8 grid in RTL verilog. Takes 578 cycles per generation but fits into a tiny tapeout tile.

Conway_V2 is to be taped out.