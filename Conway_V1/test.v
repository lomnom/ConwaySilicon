module tb;
    reg state;
    reg [0:7] neighbours;
    wire next;

    NextState cell_test_subject(state, neighbours, next);

    initial begin
        $dumpfile("wave.vcd");
        $dumpvars(0, tb);

        state = 1'b0;
        neighbours = 8'b1100001;
        #1;
        $display("state = %b, neighbours = %b, next = %b", state, neighbours, next);

        state = 1'b0;
        neighbours = 8'b1101001;
        #1;
        $display("state = %b, neighbours = %b, next = %b", state, neighbours, next);

        state = 1'b1;
        neighbours = 8'b0010001;
        #1;
        $display("state = %b, neighbours = %b, next = %b", state, neighbours, next);

        state = 1'b1;
        neighbours = 8'b1111001;
        #1;
        $display("state = %b, neighbours = %b, next = %b", state, neighbours, next);

        state = 1'b1;
        neighbours = 8'b1111111;
        #1;
        $display("state = %b, neighbours = %b, next = %b", state, neighbours, next);

        $finish;
    end
endmodule