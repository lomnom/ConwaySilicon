yosys -p "
    read_verilog cell.v
    synth -top Square -flatten
    opt_expr -mux_undef
    opt
    abc
    clean
    stat
    write_verilog -noattr -noexpr flattened.v
"