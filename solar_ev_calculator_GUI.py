#-----------------------
# Solar EV Calculator GUI version
# Sustainable Energy - Group FA26-02
#
# Purpose:
# Estimate the solar system requirements and 
# finanical feasbilibity of charging an Electric 
# vehicle using residential solar Panels
# ------------------------------------------------

import tkinter as tk
from tkinter import ttk

#import from non-GUI
from solar_ev_calculator_noGUI import (
    SQ_FT_PER_SQ_M,
    calculate_ev_energy,
    calculate_wall_energy,
    calculate_grid_cost,
    calculate_solar_size,
    calculate_number_of_panels,
    calculate_installed_capacity,
    calculate_annual_production,
    calculate_surface_area,
    calculate_solar_cost,
    calculate_net_cost,
    calculate_annual_savings,
    calculate_payback,
    calculate_lifetime_savings,
)

# (key, label, default, min, max, allow_zero)
INPUTS = [
    ("annual_miles", "Annual miles driven", 12000, 0, None, False),
    ("ev_efficiency", "EV efficiency (kWh/mile)", 0.30, 0, None, False),
    ("charging_efficiency", "Charging efficiency (%)", 90, 0, 100, False),
    ("electricity_rate", "Electricity price ($/kWh)", 0.17, 0, None, False),
    ("solar_yield", "Annual solar production (kWh/kW-year)", 1300, 0, None, False),
    ("panel_wattage", "Solar panel wattage (W)", 400, 0, None, False),
    ("panel_area", "Area of one panel (sq ft)", 21, 0, None, False),
    ("spacing", "Extra roof space for spacing (%)", 15, 0, None, True),
    ("cost_per_watt", "Installation cost ($/W)", 3.00, 0, None, False),
    ("incentive", "Solar incentive (%)", 0, 0, 100, True),
    ("system_life", "System lifetime (years)", 25, 1, 60, False),
]

