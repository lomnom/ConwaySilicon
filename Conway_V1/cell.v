// Conway's game of life implementation

module NextState(
    input state,
    input  [7:0] neighbours,
    output next
);
    /*
    Given the states of a cell's eight cell neighbours and it's state,
    output the cell's state in the subsequent generation.
    */
    wire [3:0] count;
    assign count = 
        neighbours[0] + neighbours[1] 
        + neighbours[2] + neighbours[3] 
        + neighbours[4] + neighbours[5] 
        + neighbours[6] + neighbours[7];

    assign next = (
        (count == 2'd3)
        || ((state) && (count == 2'd2))
    );
endmodule

module Cell(
    input write,
    input to_write,
    input clock,
    input [7:0] neighbours,
    output reg state
);
    /*
    A cell of conway's game of life.
    On the positive edge of write, to_write will be stored as the state of the cell.
    On the positive edge of the clock, the cell state is advanced forward one generation based
    on its current state and the states of its neighbours.
    */
    wire next_state;
    NextState state_calculator(state, neighbours, next_state);

    always @(posedge write or posedge clock) begin
        if (write)
            state <= to_write;
        else
            state <= next_state;
    end
endmodule

// Not tested! Too many gates, need to consider alternative design.
module CellSquare #(
    parameter N = 8,
    // Number of bits needed to specify a coordinate. clog2(x) = ceil(log2(x))
    parameter BIT_WIDTH = $clog2(N) 
)(
    input [BIT_WIDTH-1:0] x_select,
    input [BIT_WIDTH-1:0] y_select,
    input reset,
    input write,
    input to_write,
    input clock,
    output state_output
);
    /*
    A square of cells of conway's game of life.
    x_select and y_select always select a cell.
    state is always the state of the selected cell.
    On the positive edge of write, to_write is written to the state of the selected cell.
    On the positive edge of the clock, all cells are advanced forward one generation.

    origin: (0, 0), top left corner: (0, N-1), bottom right corner: (N-1, 0)
    The grid wraps around at the edges when considering neighbours.
    Coords are bounded [0, N)
    */

    wire state [0:N-1][0:N-1]; // state[x][y] gives the state of the cell at (x, y)
    
    genvar x;
    genvar y;
    generate 
        for (x = 0; x < N; x = x+1) begin : gen_x
            for (y = 0; y < N; y = y+1) begin : gen_y
                // A write occurs on chip-wide reset or if write is pulled high when the cell is selected
                wire cell_write;
                assign cell_write = reset | (x_select == x && y_select == y && write);
                wire cell_to_write;
                assign cell_to_write = (!reset && to_write);

                // Neighbours
                wire [7:0] cell_neighbours;
                assign cell_neighbours = {
                    state[(x-1 + N) % N ][(y + N) % N   ],
                    state[(x+1 + N) % N ][(y + N) % N   ],
                    state[(x + N) % N   ][(y-1 + N) % N ],
                    state[(x + N) % N   ][(y+1 + N) % N ],
                    state[(x-1 + N) % N ][(y-1 + N) % N ],
                    state[(x+1 + N) % N ][(y+1 + N) % N ],
                    state[(x-1 + N) % N ][(y+1 + N) % N ],
                    state[(x+1 + N) % N ][(y-1 + N) % N ]
                };

                Cell single_cell(cell_write, cell_to_write, clock, cell_neighbours, state[x][y]);
            end
        end
    endgenerate


    assign state_output = state[x_select][y_select];
endmodule