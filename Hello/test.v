module tb;
    reg A, B;
    wire Y;

    HELLO g1(A, B, Y);

    initial begin
        $dumpfile("wave.vcd");
        $dumpvars(0, tb);

        A = 1'b1;
        B = 1'b1;
        #5;

        A = 1'b0;
        B = 1'b1;
        #5

        A = 1'b1;
        B = 1'b0;
        #5

        A = 1'b0;
        B = 1'b0;
        #5

        $display("Y = %b", Y);

        $finish;
    end
endmodule