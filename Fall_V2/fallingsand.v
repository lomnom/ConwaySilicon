// Falling sand chip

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

module Nand8(
    output [7:0] Y,
    input [7:0] A,
    input [7:0] B
);
    genvar i;
    generate 
        for (i = 0; i < 8; i = i+1) begin : gates
            nand nand_gate(Y[i], A[i], B[i]);
        end
    endgenerate
endmodule

module SingleFall(
    input [7:0] sand,
    output [7:0] fall
);
    /*
    Treats the input as a column of sand & air blocks, applies the effect of gravity to make
    blocks above air fall one block down.
    Eg:

    7 X     X
    6 X     X
    5 X      
    4       X
    3 X --> X 
    2 X       
    1       X
    0 X     X
    ---------
    1 for sand present, 0 for air present
    */
    wire [7:0] block_above; // block_above[i] = the block vertically above block #i
    assign block_above = {1'b0, sand[7:1]}; // splits & bitstrings are highest to lowest index.

    wire [7:0] block_below;
    assign block_below = {sand[6:0], 1'b1}; 

    // Let Bt be a block at time t, ^t be the block above at time t and 
    // vt be the block below at time t.
    // Bt+1 = {
    //    1 if Bt = 0 AND ^t = 1
    //    0 if Bt = 1 AND vt = 0
    //    Bt otherwise
    // }
    wire [7:0] i1;
    Not8 g1(i1, sand);
    wire[7:0] i2;
    And8 g2(i2, block_above, i1);
    wire [7:0] i5;
    And8 g5(i5, block_below, sand);
    Or8 g6(fall, i2, i5);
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