SIM = icarus
TOPLEVEL_LANG = verilog

VERILOG_SOURCES = $(PWD)/cell.v
# Gate-level simulation on synthesised netlist
# VERILOG_SOURCES = $(PWD)/flattened.v $(shell yosys-config --datdir)/simcells.v 

COCOTB_TOPLEVEL = Square
COCOTB_TEST_MODULES = test_chip

include $(shell cocotb-config --makefiles)/Makefile.sim