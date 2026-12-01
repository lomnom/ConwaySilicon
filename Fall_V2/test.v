module tb;
    reg [0:7] sand;
    wire [0:7] fall;
    integer i;

    Fall fall_test_subject(sand, fall);

    initial begin
        $dumpfile("wave.vcd");
        $dumpvars(0, tb);

        for (i = 0; i < 8'b11111111; i = i + 1) begin
            sand = i;
            #1;
            $display("sand = %b, fall = %b", sand, fall);
        end

        $finish;
    end
endmodule