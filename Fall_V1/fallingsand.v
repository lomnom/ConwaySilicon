// Falling sand chip

module StayDetector(
    input [7:0] sand,
    output [7:0] stay
);
    /*
    A block falls iff there is air below it.
    Block at index 0 is the lowest.

    stay = 
    | 0 for all blocks above lowest air
    | 1 for all other blocks
    */

    assign stay[0] = 1'b1;
    assign stay[1] = sand[0];

    genvar i;
    generate
        for (i = 2; i < 8; i = i+1) begin : gates
            and stay_check(stay[i], stay[i-1], sand[i-1]);
        end
    endgenerate
endmodule

module And8(
    output [7:0] Y,
    input [7:0] A,
    input [7:0] B
);
    genvar i;
    generate 
        for (i = 0; i < 8; i = i+1) begin : gates
            and and_gate(Y[i], A[i], B[i]);
        end
    endgenerate
endmodule

module Not8(
    output [7:0] Y,
    input [7:0] A
);
    genvar i;
    generate 
        for (i = 0; i < 8; i = i+1) begin : gates
            not not_gate(Y[i], A[i]);
        end
    endgenerate
endmodule

module Or8(
    output [7:0] Y,
    input [7:0] A,
    input [7:0] B
);
    genvar i;
    generate 
        for (i = 0; i < 8; i = i+1) begin : gates
            or or_gate(Y[i], A[i], B[i]);
        end
    endgenerate
endmodule

module Shifter(
    input [7:0] sand,
    input [7:0] stay,
    output [7:0] out
);
    /*
    Make all blocks with stay = 0 overwrite the block below and set its 
    current state to 0.

    Assume that for some i, stay[0,i] = 1 and stay[i+1, 7] = 0 and stay[i] = 0 (lowest air)
    OR stay[0, 7] = 1
    */
    wire [7:0] stay_c;
    Not8 stay_inverter(stay_c, stay);

    wire [7:0] staying;
    And8 stay_finder(staying, sand, stay);

    wire [7:0] shifting;
    And8 shift_finder(shifting, sand, stay_c);

    wire [7:0] shifted;
    assign shifted = {1'b0, shifting[7:1]};

    Or8 merger(out, staying, shifted);
endmodule

module SingleFall(
    input [7:0] sand,
    output [7:0] fall
);
    /*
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
    1 for sand present, 0 for air present
    */
    wire [7:0] stay;
    StayDetector stay_detector(sand, stay);

    Shifter shifter(sand, stay, fall);
endmodule

module Fall(
    input [7:0] sand,
    output [7:0] fall
);
    /*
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
    */

    // 7 iterations as a block can fall at most 7 blocks down
    wire [7:0] pass_1;
    SingleFall fall_1(sand, pass_1);

    wire [7:0] pass_2;
    SingleFall fall_2(pass_1, pass_2);

    wire [7:0] pass_3;
    SingleFall fall_3(pass_2, pass_3);

    wire [7:0] pass_4;
    SingleFall fall_4(pass_3, pass_4);

    wire [7:0] pass_5;
    SingleFall fall_5(pass_4, pass_5);

    wire [7:0] pass_6;
    SingleFall fall_6(pass_5, pass_6);

    SingleFall fall_7(pass_6, fall);
endmodule