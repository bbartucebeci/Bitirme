# Vivado 2024.2 block design + bitstream for the M0 MLP on the KV260.
#   vivado -mode batch -source build_m0.tcl      (PL clock: env M0_CLK_MHZ, default 250)
# Needs the HLS IP: fpga_m0/hls/run.bat p448 csynth export
#
# Design:  PS (Zynq UltraScale+) --HPM0_FPD--> SmartConnect --> AXI DMA (lite), mlp_top (control), AXI Timer
#          AXI DMA MM2S (128-bit) --> mlp_top in_r ; mlp_top out_r --> AXI DMA S2MM ; DMA masters --> S_AXI_HP0_FPD
#          mlp_top interrupt (ap_done) --> AXI Timer capturetrig0  (the latency counter read by the board script)
# Outputs: fpga_m0/vivado/build/m0.bit, m0.hwh and timing/utilization reports.

set here [file dirname [file normalize [info script]]]
set hls_ip [file normalize $here/../hls/build/p448/sol/impl/ip]
set clk_mhz [expr {[info exists ::env(M0_CLK_MHZ)] ? $::env(M0_CLK_MHZ) : 250}]
# Build dir: env M0_BUILD_DIR (keep it short on Windows; deep paths break IP generation), default ./build
set out [expr {[info exists ::env(M0_BUILD_DIR)] ? [file normalize $::env(M0_BUILD_DIR)] : "$here/build"}]
file mkdir $out

create_project -force m0 $out/proj -part xck26-sfvc784-2LV-c
set_property board_part xilinx.com:kv260_som:part0:1.4 [current_project]
set_property board_connections {som240_1_connector xilinx.com:kv260_carrier:som240_1_connector:1.3} [current_project]
set_property ip_repo_paths $hls_ip [current_project]
update_ip_catalog

create_bd_design m0

# Processing system with the KV260 preset, one HPM master, one 128-bit HP slave, PL clock 0.
set ps [create_bd_cell -type ip -vlnv xilinx.com:ip:zynq_ultra_ps_e zynq]
apply_bd_automation -rule xilinx.com:bd_rule:zynq_ultra_ps_e -config {apply_board_preset 1} $ps
set_property -dict [list \
    CONFIG.PSU__USE__M_AXI_GP0 {1} \
    CONFIG.PSU__USE__M_AXI_GP1 {0} \
    CONFIG.PSU__USE__M_AXI_GP2 {0} \
    CONFIG.PSU__USE__S_AXI_GP2 {1} \
    CONFIG.PSU__SAXIGP2__DATA_WIDTH {128} \
    CONFIG.PSU__FPGA_PL0_ENABLE {1} \
    CONFIG.PSU__CRL_APB__PL0_REF_CTRL__FREQMHZ $clk_mhz \
] $ps

set mlp [create_bd_cell -type ip -vlnv bilkent.edu.tr:pulsar:mlp_top:1.0 mlp]
set dma [create_bd_cell -type ip -vlnv xilinx.com:ip:axi_dma axi_dma]
set_property -dict [list \
    CONFIG.c_include_sg {0} \
    CONFIG.c_sg_length_width {26} \
    CONFIG.c_m_axi_mm2s_data_width {128} \
    CONFIG.c_m_axis_mm2s_tdata_width {128} \
    CONFIG.c_m_axi_s2mm_data_width {128} \
    CONFIG.c_s_axis_s2mm_tdata_width {128} \
    CONFIG.c_mm2s_burst_size {16} \
    CONFIG.c_s2mm_burst_size {16} \
] $dma
set timer [create_bd_cell -type ip -vlnv xilinx.com:ip:axi_timer axi_timer]

# Explicit interconnect (connection automation created a dangling SmartConnect).
set rst [create_bd_cell -type ip -vlnv xilinx.com:ip:proc_sys_reset rst_pl]
set smc_ctl [create_bd_cell -type ip -vlnv xilinx.com:ip:smartconnect smc_ctl]
set_property -dict [list CONFIG.NUM_SI {1} CONFIG.NUM_MI {3}] $smc_ctl
set smc_dat [create_bd_cell -type ip -vlnv xilinx.com:ip:smartconnect smc_dat]
set_property -dict [list CONFIG.NUM_SI {2} CONFIG.NUM_MI {1}] $smc_dat

# Control path: PS master -> DMA lite, kernel control, timer.
connect_bd_intf_net [get_bd_intf_pins zynq/M_AXI_HPM0_FPD] [get_bd_intf_pins smc_ctl/S00_AXI]
connect_bd_intf_net [get_bd_intf_pins smc_ctl/M00_AXI] [get_bd_intf_pins axi_dma/S_AXI_LITE]
connect_bd_intf_net [get_bd_intf_pins smc_ctl/M01_AXI] [get_bd_intf_pins mlp/s_axi_control]
connect_bd_intf_net [get_bd_intf_pins smc_ctl/M02_AXI] [get_bd_intf_pins axi_timer/S_AXI]
# Data path: DMA masters -> PS DDR through HP0.
connect_bd_intf_net [get_bd_intf_pins axi_dma/M_AXI_MM2S] [get_bd_intf_pins smc_dat/S00_AXI]
connect_bd_intf_net [get_bd_intf_pins axi_dma/M_AXI_S2MM] [get_bd_intf_pins smc_dat/S01_AXI]
connect_bd_intf_net [get_bd_intf_pins smc_dat/M00_AXI] [get_bd_intf_pins zynq/S_AXI_HP0_FPD]
# Streams and the latency capture.
connect_bd_intf_net [get_bd_intf_pins axi_dma/M_AXIS_MM2S] [get_bd_intf_pins mlp/in_r]
connect_bd_intf_net [get_bd_intf_pins mlp/out_r] [get_bd_intf_pins axi_dma/S_AXIS_S2MM]
connect_bd_net [get_bd_pins mlp/interrupt] [get_bd_pins axi_timer/capturetrig0]

# Single clock domain (pl_clk0) and one synchronous reset for every PL block.
connect_bd_net [get_bd_pins zynq/pl_resetn0] [get_bd_pins rst_pl/ext_reset_in]
foreach pin [get_bd_pins -quiet -filter {TYPE == clk && DIR == I} -of_objects [get_bd_cells]] {
    if {[llength [get_bd_nets -quiet -of_objects $pin]] == 0} {
        connect_bd_net [get_bd_pins zynq/pl_clk0] $pin
    }
}
foreach pin {smc_ctl/aresetn smc_dat/aresetn axi_dma/axi_resetn mlp/ap_rst_n axi_timer/s_axi_aresetn} {
    connect_bd_net [get_bd_pins rst_pl/peripheral_aresetn] [get_bd_pins $pin]
}
assign_bd_address
validate_bd_design
save_bd_design

set bd_file [get_files m0.bd]
make_wrapper -files $bd_file -top
add_files -norecurse [file normalize $out/proj/m0.gen/sources_1/bd/m0/hdl/m0_wrapper.v]
set_property top m0_wrapper [current_fileset]

set_property synth_checkpoint_mode Hierarchical $bd_file
generate_target {synthesis implementation} $bd_file
launch_runs impl_1 -to_step write_bitstream -jobs 8
wait_on_run impl_1
if {[get_property PROGRESS [get_runs impl_1]] != "100%"} { error "implementation failed" }

open_run impl_1
report_timing_summary -file $out/timing_summary.rpt
report_utilization -file $out/utilization.rpt
report_utilization -hierarchical -hierarchical_depth 3 -file $out/utilization_hier.rpt
report_power -file $out/power.rpt
file copy -force [glob $out/proj/m0.runs/impl_1/*.bit] $out/m0.bit
file copy -force $out/proj/m0.gen/sources_1/bd/m0/hw_handoff/m0.hwh $out/m0.hwh
set pl0 [expr {1000.0 / [get_property PERIOD [get_clocks clk_pl_0]]}]
set wns [get_property SLACK [get_timing_paths -max_paths 1 -nworst 1 -setup]]
puts "M0_BUILD_DONE pl_clk0_actual_mhz=$pl0 wns_ns=$wns"
