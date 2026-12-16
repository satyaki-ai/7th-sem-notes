"""Step-flow figures (two-row 'snake' layout) for Units 2, 3 and 4."""
from figlib import *

step_flow("02_selection", "Selecting a sensor in six steps", "ask these in order before you buy", [
    "Define the measurand\nand the range", "Set accuracy, speed,\nselectivity needs", "Check environment\nand safety rules",
    "Check power, size,\ninterface", "Compare cost\nand lifetime", "Test and calibrate\na sample"], ncol=3)

step_flow("03_calibration_flow", "How sensor characteristics are determined (calibration)", "known reference inputs in → outputs recorded → errors calculated", [
    "Put the sensor in a\ncontrolled chamber", "Apply known reference\ninputs step by step", "Record output going\nUP, then DOWN",
    "Repeat the cycle\nseveral times", "Fit a line by\nleast squares", "Calculate S, linearity,\nhysteresis,\nrepeatability",
    "Step-input test:\nresponse &\nrecovery time", "Long-term test:\ndrift & stability"], ncol=4)

step_flow("03_modelling", "Modelling a sensor from its impedance data", "the equivalent-circuit loop", [
    "Measure the impedance\nspectrum (EIS)", "Look at Nyquist +\nBode shapes", "Propose a circuit\nfrom the physics",
    "Fit by complex\nnon-linear least\nsquares (CNLS)", "Check: small error,\nphysically sensible\nvalues?", "Track the sensing\nelement vs the\nmeasurand",
    "Build the calibration\nmodel; design the\nelectronics"], ncol=4,
    loop_note="if step 5 fails (big error or impossible values) → go back to step 3 and try another circuit")

step_flow("04_fab_flow", "Fabrication flow of a sensor and a smart sensor", "from bare substrate to calibrated smart sensor", [
    "Substrate: alumina,\nSi, glass, polymer", "Clean the\nsubstrate", "Electrodes: screen print /\nphotolithography /\nelectroplating",
    "Sensing film: PVD, CVD,\nanodization, sol-gel", "Anneal / cure", "Join with electronics:\nCMOS chip or hybrid",
    "Wire bond\nand package", "Calibrate, test,\nstore TEDS"], ncol=4)
