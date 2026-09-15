
import os
import shutil
import argparse

parser = argparse.ArgumentParser(description="Run cocotb tests")
parser.add_argument("-extend", help="extend the command")
args = parser.parse_args()

os.environ["CARAVEL_ROOT"] = "/opt/caravel"
os.environ["MCW_ROOT"] = "/tmp/tmpvdork3no/repo/mgmt_core_wrapper"

os.chdir("/tmp/tmpvdork3no/repo/verilog/dv/cocotb")

command = "python3 /usr/local/bin/caravel_cocotb --CI -no_docker -design_info /tmp/tmpvdork3no/design_info.runtime.yaml -test hello_world -tag run_15_Sep_14_42_34_91/RTL-hello_world/rerun   -sim RTL -corner nom-t  -seed 1789483360 "
if args.extend is not None:
    command += f" {args.extend}"
os.system(command)

shutil.copyfile("/tmp/tmpvdork3no/repo/verilog/dv/cocotb/sim/run_15_Sep_14_42_34_91/RTL-hello_world/rerun.py", "/tmp/tmpvdork3no/repo/verilog/dv/cocotb/sim/run_15_Sep_14_42_34_91/RTL-hello_world/rerun/RTL-hello_world/rerun.py")
