"""Run the workflow of timflow-levee-toolkit for the project 'myfirstzak'.

Fill in the settings below, then run from this folder, in the Python environment with the toolkit:

    python run.py setup                 # notebooks 00, 11, 12, 13 and 15 (set-up, downloads, piezometers)
    python run.py                       # notebooks 51 and 52 for all TRANSECTS, then 60
    python run.py <transect> ...        # notebooks 51 and 52 for these transects, then 60

The notebooks of the toolkit are not changed: the executed copies are saved in this project
(see `tlt.run_notebooks` and `tlt.run_transects`).
"""

import sys
from pathlib import Path

import timflow_levee_toolkit as tlt

PROJECT_DIR = Path(__file__).resolve().parent

# Download period for notebooks 11 and 12: (tmin, tmax), None for no limit
DOWNLOAD_PERIOD = (None, None)

# Model period (start, end), e.g. ("2026-01-30", "2026-02-06"); notebook 15 shows candidate periods
PERIOD = None

# Transects to run; empty: all transects of the transects metadata
TRANSECTS = []

# Calibration set per transect: the code of the calibration cell of notebook 52. A transect that is not
# listed uses the set of the notebook (the Papendrecht example: two aquifers). Example for one aquifer:
#
# CALIBRATION["<transect>"] = """
# cal.set_aquifer_parameter("c", layers=0, pmin=2, pmax=500, log_scale=True, inhoms=["river"])
# cal.set_aquifer_parameter("c", layers=0, pmin=500, pmax=7000, log_scale=True, inhoms=["foreland", "hinterland"])
# cal.set_aquifer_parameter(
#     "Saq", layers=0, pmin=1e-6, pmax=1e-2, log_scale=True, inhoms=["river", "foreland", "hinterland"],
#     model="transient",
# )
# """
CALIBRATION = dict()

# Transects without their own set: keep the loading efficiency of the parameter file (True) or calibrate it
FIX_LOADING_EFFICIENCY = True

SETUP = ["00 Set up project", "11 Download BRO groundwater levels", "12 Download river levels (Rijkswaterstaat)",
         "13 Piezometer locations", "15 Overview of measurements"]

if __name__ == "__main__":
    if sys.argv[1:] == ["setup"]:
        tlt.run_notebooks(PROJECT_DIR, SETUP, download_period=DOWNLOAD_PERIOD)
    else:
        tlt.run_transects(PROJECT_DIR, sys.argv[1:] or TRANSECTS, PERIOD, calibration=CALIBRATION,
                          fix_loading_efficiency=FIX_LOADING_EFFICIENCY)
