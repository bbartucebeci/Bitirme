# Vitis HLS 2024.2 flow for the M0 MLP kernel.
#   set M0_CFG=p448 & set M0_STEPS=csim csynth cosim & vitis_hls -f run_hls.tcl
#   M0_CFG:   p64 | p448 | p1792   (multiply-adds per clock cycle, summed over the three layers)
#   M0_STEPS: any of csim csynth cosim export
# Builds into fpga_m0/hls/build/<config>/ (gitignored).

set here [file dirname [file normalize [info script]]]
set cfg $::env(M0_CFG)
set steps $::env(M0_STEPS)

# L1_PO L1_PI L2_PO L2_PI L3_PO L3_PI
array set PAR {
    p64   {16  4  8  4  8  2}
    p448  {32  8 16  8 16  4}
    p1792 {64 16 32 16 32  8}
}
if {![info exists PAR($cfg)]} { error "unknown config '$cfg' (use p64, p448 or p1792)" }
lassign $PAR($cfg) l1po l1pi l2po l2pi l3po l3pi
set cflags "-I$here -DL1_PO=$l1po -DL1_PI=$l1pi -DL2_PO=$l2po -DL2_PI=$l2pi -DL3_PO=$l3po -DL3_PI=$l3pi"

file mkdir $here/build
cd $here/build
set reset [expr {"csynth" in $steps ? "-reset" : ""}]
open_project {*}$reset $cfg
set_top mlp_top
add_files $here/mlp.cpp -cflags $cflags
add_files -tb $here/tb_mlp.cpp -cflags $cflags
open_solution {*}$reset sol -flow_target vivado
set_part xck26-sfvc784-2LV-c
create_clock -period 4 -name default   ;# 250 MHz

if {"csim" in $steps}   { csim_design -argv "$here/data 1000" }
if {"csynth" in $steps} { csynth_design }
if {"cosim" in $steps}  { cosim_design -argv "$here/data 20" -trace_level none }
if {"export" in $steps} { export_design -format ip_catalog -rtl verilog -vendor bilkent.edu.tr -library pulsar -version 1.0 }
exit
