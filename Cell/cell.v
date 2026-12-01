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
    wire [2:0] count;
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
    input write_enable,
    input to_write,
    input clock,
    input [7:0] neighbours,
    output reg state
);
    /*
    A cell of conway's game of life.
    When write_enable is 1, to_write will be stored as the state of the cell. (asynchronous)
    On the positive edge of the clock, the cell state is advanced forward one generation based
    on its current state and the states of its neighbours.
    */
    wire next_state;
    NextState state_calculator(state, neighbours, next_state);

    always @(posedge write_enable or posedge clock) begin
        if (write_enable)
            state <= to_write;
        else
            state <= next_state;
    end
endmodule