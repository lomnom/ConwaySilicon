// Falling sand chip

module Fall(
    input  [7:0] sand,
    output [7:0] fall
);
    wire [1:0] p0 = sand[0] + sand[1];
    wire [1:0] p1 = sand[2] + sand[3];
    wire [1:0] p2 = sand[4] + sand[5];
    wire [1:0] p3 = sand[6] + sand[7];

    wire [2:0] q0 = p0 + p1;
    wire [2:0] q1 = p2 + p3;

    wire [3:0] count = q0 + q1;

    genvar i;
    generate
        for (i = 0; i < 8; i = i + 1) begin
            assign fall[i] = count > i;
        end
    endgenerate
endmodule