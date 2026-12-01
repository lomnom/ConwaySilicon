// One cell in conway's game of life
// Requires ../Fall_V1/fallingsand.v (synthesizes better)
// Or ../Fall_V2/fallingsand.v

module ConwayNext(
    input current,
    input [7:0] neighbour,
    output next
);
    /*
    Takes in a cell's current state and the state of all 8 neighbours.
    Outputs the next state of the cell

    There are only two cases which result in a live cell.
    A life cell survives iff it has 2 or 3 neighbours
    A dead cell becomes alive iff it has 3 neighbours.
    */

    // Count neighbours with counter.
    wire [7:0] count;
    Fall counter(neighbour, count);

    // e2 is 1 iff there are two neighbours.
    // e3 is 1 iff there are three neighbours.
    wire not_at_least_3;
    not check_at_least_three(not_at_least_3, count[2]);

    wire e2;
    and check_equal_two(e2, not_at_least_3, count[1]);

    wire not_at_least_4;
    not check_at_least_four(not_at_least_4, count[3]);

    wire e3;
    and check_equal_three(not_at_least_4, count[1]);

    // Life/death logic
    wire i1;
    or g1(i1, e2, e3);
    wire i2;
    and g2(i2, i1, current);
    wire i3;
    not g3(i3, current);
    wire i4;
    and g4(i4, i3, e3);
    
    or g5(next, i4, i2);

endmodule
