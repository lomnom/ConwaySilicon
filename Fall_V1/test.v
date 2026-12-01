module tb;
    reg [0:7] sand;
    wire [0:7] fall;
    // wire [0:7] stay;

    Fall fall_test_subject(sand, fall);
    // SingleFall fall_test_subject(sand, fall);
    // StayDetector stay_test_subject(sand, stay);

    initial begin
        $dumpfile("wave.vcd");
        $dumpvars(0, tb);

        sand = 8'b11010011;
        #5;

        $display("sand = %b, fall = %b", sand, fall);
        // $display("sand = %b, stay = %b", sand, stay);

        $finish;
    end
endmodule