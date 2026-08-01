
import os
import shutil
import argparse

parser = argparse.ArgumentParser(description="Run cocotb tests")
parser.add_argument("-extend", help="extend the command")
args = parser.parse_args()

os.environ["CARAVEL_ROOT"] = "/opt/caravel"
os.environ["MCW_ROOT"] = "/tmp/tmpqkju3lej/repo/mgmt_core_wrapper"

os.chdir("/tmp/tmpqkju3lej/repo/verilog/dv/cocotb")

command = "python3 /usr/local/bin/caravel_cocotb --CI -no_docker -design_info /tmp/tmpqkju3lej/design_info.runtime.yaml -test counter_la_reset -tag run_01_Aug_02_16_48_43/RTL-counter_la_reset/rerun   -sim RTL -corner nom-t  -seed 1785550680 "
if args.extend is not None:
    command += f" {args.extend}"
os.system(command)

shutil.copyfile("/tmp/tmpqkju3lej/repo/verilog/dv/cocotb/sim/run_01_Aug_02_16_48_43/RTL-counter_la_reset/rerun.py", "/tmp/tmpqkju3lej/repo/verilog/dv/cocotb/sim/run_01_Aug_02_16_48_43/RTL-counter_la_reset/rerun/RTL-counter_la_reset/rerun.py")
