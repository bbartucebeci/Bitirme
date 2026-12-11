@echo off
rem Usage: run.bat <p64|p448|p1792> <steps...>   e.g.  run.bat p448 csim csynth
set M0_CFG=%1
shift
set M0_STEPS=%1 %2 %3 %4
call C:\Xilinx\Vitis_HLS\2024.2\bin\vitis_hls.bat -f "%~dp0run_hls.tcl"
