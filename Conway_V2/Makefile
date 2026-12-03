SIM = icarus
TOPLEVEL_LANG = verilog

MODE ?= normal

ifeq ($(MODE),normal)
	VERILOG_SOURCES = $(PWD)/cell.v
else ifeq ($(MODE),flattened)
	VERILOG_SOURCES = $(PWD)/flattened.v $(shell yosys-config --datdir)/simcells.v 
endif

COCOTB_TOPLEVEL = Square
COCOTB_TEST_MODULES = test_chip

include $(shell cocotb-config --makefiles)/Makefile.sim