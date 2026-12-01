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
import math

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

def run_calculations(v):
    # same steps as main() from non_GUI
    r = {}
    r["ev_energy"] = calculate_ev_energy(v["annual_miles"], v["ev_efficiency"])
    r["wall_energy"] = calculate_wall_energy(r["ev_energy"], v["charging_efficiency"] / 100)
    r["grid_cost"] = calculate_grid_cost(r["wall_energy"], v["electricity_rate"])
    r["solar_size"] = calculate_solar_size(r["wall_energy"], v["solar_yield"])
    r["panels"] = calculate_number_of_panels(r["solar_size"], v["panel_wattage"])
    r["installed_capacity"] = calculate_installed_capacity(r["panels"], v["panel_wattage"])
    r["annual_production"] = calculate_annual_production(r["installed_capacity"], v["solar_yield"])
    r["panel_area"], r["roof_area"] = calculate_surface_area(
        r["panels"], v["panel_area"], 1 + v["spacing"] / 100
    )
    r["solar_cost"] = calculate_solar_cost(r["installed_capacity"], v["cost_per_watt"])
    r["net_cost"] = calculate_net_cost(r["solar_cost"], v["incentive"] / 100)
    r["annual_savings"] = calculate_annual_savings(
        r["wall_energy"], r["annual_production"], v["electricity_rate"]
    )
    r["payback"] = calculate_payback(r["net_cost"], r["annual_savings"])
    r["lifetime_savings"] = calculate_lifetime_savings(
        r["net_cost"], r["annual_savings"], v["system_life"]
    )
    return r

def format_report(v, r):
   
    life = v["system_life"] #readout
    lines = [
        "EV ENERGY REQUIREMENTS",
        f"  Energy used by EV:            {r['ev_energy']:,.0f} kWh/yr",
        f"  Electricity from house:       {r['wall_energy']:,.0f} kWh/yr",
        "",
        "GRID CHARGING",
        f"  Annual grid charging cost:    ${r['grid_cost']:,.2f}",
        "",
        "SOLAR SYSTEM",
        f"  Required capacity:            {r['solar_size']:.2f} kW",
        f"  Panels needed:                {r['panels']}",
        f"  Installed capacity:           {r['installed_capacity']:.2f} kW",
        f"  Annual production:            {r['annual_production']:,.0f} kWh/yr",
        "",
        "SURFACE AREA",
        f"  Panel area:                   {r['panel_area']:,.1f} sq ft "
        f"({r['panel_area'] / SQ_FT_PER_SQ_M:,.1f} m²)",
        f"  Roof area (with spacing):     {r['roof_area']:,.1f} sq ft "
        f"({r['roof_area'] / SQ_FT_PER_SQ_M:,.1f} m²)",
        "",
        "SOLAR COST",
        f"  Installation cost:            ${r['solar_cost']:,.2f}",
        f"  Net cost after incentives:    ${r['net_cost']:,.2f}",
        "",
        "FINANCIAL RESULTS",
        f"  Annual savings:               ${r['annual_savings']:,.2f}",
        f"  Simple payback period:        {r['payback']:.1f} years",
        f"  {f'Net savings over {life:.0f} years:':<30}${r['lifetime_savings']:,.2f}",
    ]
    if r["payback"] > life:
        lines.append("  Note: the system does not pay for itself within its lifetime.")
    return "\n".join(lines)

class SolarEVApp(tk.Tk):
    def __init__(self):

        super().__init__()
        self.title("Solar EV Charging Calculator") # left side: one labeled box per input
        self.entries = {}
        form = ttk.Frame(self, padding=12) 
        form.grid(row=0, column=0, sticky="n")

        for row, (key, label, default, lo, hi, allow_zero) in enumerate(INPUTS):
            ttk.Label(form, text=label).grid(row=row, column=0, sticky="w", pady=2)
            entry = ttk.Entry(form, width=10, justify="right")
            entry.insert(0, str(default))
            entry.grid(row=row, column=1, padx=(8, 0), pady=2)
            self.entries[key] = entry

        ttk.Button(form, text="Calculate", command=self.calculate).grid(
            row=len(INPUTS), column=0, columnspan=2, sticky="ew", pady=(10, 0))

        # right side: plain text readout
        self.output = tk.Text(self, width=62, height=30, font=("Consolas", 11),
                              padx=10, pady=10)
        self.output.grid(row=0, column=1, sticky="nsew", padx=(0, 12), pady=12)

        self.bind("<Return>", lambda event: self.calculate())
        self.calculate()

    def read_inputs(self):
        # same checks as get_input in the no GUI version
        values, errors = {}, []

        for key, label, default, lo, hi, allow_zero in INPUTS:
            text = self.entries[key].get().strip()
            try:
                value = float(text)
            except ValueError:
                errors.append(f"{label}: enter a number.")
                continue
            if not math.isfinite(value):
                errors.append(f"{label}: enter a finite number.")
                continue

            if value < lo or (value == 0 and not allow_zero):
                errors.append(f"{label}: must be greater than {lo}.")
            elif hi is not None and value > hi:
                errors.append(f"{label}: must be at most {hi}.")
            else:
                values[key] = value

        return values, errors

    def calculate(self):
        values, errors = self.read_inputs()

        if errors:
            text = "Please fix these inputs:\n\n" + "\n".join(errors)
        else:
            text = format_report(values, run_calculations(values))

        self.output.configure(state="normal")
        self.output.delete("1.0", "end")
        self.output.insert("1.0", text)
        self.output.configure(state="disabled")


if __name__ == "__main__":
    app = SolarEVApp()
    app.mainloop()