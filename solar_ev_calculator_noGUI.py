#-----------------------
# Solar EV Calculator non-GUI version
# Sustainable Energy - Group FA26-02
#
# Purpose:
# Estimate the solar system requirements and 
# finanical feasbilibity of charging an Electric 
# vehicle using residential solar Panels
# ------------------------------------------------

import math

#to run this code, in terminal or VS code, type: python3 solar_ev_calculatornoGUI.py

SQ_FT_PER_SQ_M = 10.7639

INPUTS = [

    ("annual_miles", "Annual miles driven")
]

def calculate_ev_energy(annual_miles, efficiency_kwh_per_mile):

    # energy used by the EV (at the battery)
    # annual_miles = miles driven per year
    # efficiency_kwh_per_mile = vehicle's kWh/mile given by MFG (e.g. 0.30)

    return annual_miles * efficiency_kwh_per_mile

def calculate_wall_energy(ev_energy, charging_efficiency):

    # electricity supplied by the house after charging losses
    # charging_efficiency as a decimal (e.g. 0.90)

    return ev_energy / charging_efficiency

def calculate_grid_cost(wall_energy, electricity_rate):

    # annual cost of charging the ev from a normal grid supplied charger
    # $/kWh

    return wall_energy * electricity_rate

def calculate_solar_size(wall_energy, solar_yield):

    # we need the required solar array size in kW
    # solar_yield = electricity generated yearly by 1kW of solar panels

    return wall_energy / solar_yield

def calculate_number_of_panels(solar_size_kw, panel_wattage):

    # given previous number, this gives us the number of solar panels needed
    # rounded up as you cant have half of a solar panel

    required_watts = solar_size_kw * 1000

    return math.ceil(required_watts / panel_wattage)

def calculate_installed_capacity(number_of_panels, panel_wattage):

    # total solar capacity given our whole number of panels
    return (number_of_panels * panel_wattage) / 1000

def calculate_annual_production(installed_capacity_kw, solar_yield):

    # what the installed (rounded up) array actually produces per year
    return installed_capacity_kw * solar_yield

def calculate_surface_area(number_of_panels, panel_area_sq_ft, spacing_factor):

    # roof area needed for the panels
    # spacing_factor adds room for gaps, walkways and setbacks (e.g. 1.15 = +15%)

    panel_area = number_of_panels * panel_area_sq_ft
    roof_area = panel_area * spacing_factor

    return panel_area, roof_area

def calculate_solar_cost(installed_capacity_kw, cost_per_watt):

    # solar installation costs (Averages ~)

    installed_watts = installed_capacity_kw * 1000

    return installed_watts * cost_per_watt


def calculate_net_cost(solar_cost, incentive_rate):
   

    return solar_cost * (1 - incentive_rate)

def calculate_annual_savings(wall_energy, annual_production, electricity_rate):

    offset_energy = min(wall_energy, annual_production)

    return offset_energy * electricity_rate

def calculate_payback(net_solar_cost, annual_savings):

    # given all variables what our payback period is in years

    if annual_savings <= 0:
        return float("inf")

    return net_solar_cost / annual_savings

def calculate_lifetime_savings(net_solar_cost, annual_savings, system_life_years):

    # total profit (or loss) over the life of the panels
    return annual_savings * system_life_years - net_solar_cost

#input helper
def get_input(prompt, default, min_value=0.0, max_value=None, allow_zero=False):

    # asks for a number, uses the default if the user just hits Enter,
    # and keeps asking until the value is valid

    while True:
        text = input(f"{prompt} [{default}]: ").strip()

        if text == "":
            return default

        try:
            value = float(text)
        except ValueError:
            print("  Please enter a number.")
            continue

        if not math.isfinite(value):
            print("Please enter a finite number:")
            continue

        if value < min_value or (value == 0 and not allow_zero):
            print(f"  Value must be greater than {min_value}.")
            continue

        if max_value is not None and value > max_value:
            print(f"  Value must be at most {max_value}.")
            continue

        return value

#main()

def main():

    print("--------------------------------------------")
    print("     SOLAR EV CHARGING CALCULATOR")
    print("--------------------------------------------")
    print("Press Enter to accept the [default] value.\n")

    # USER INPUTS

    annual_miles = get_input("Annual miles driven", 12000)
    ev_efficiency = get_input("EV efficiency (kWh/mile)", 0.30)
    charging_efficiency_percent = get_input("Charging efficiency (%)", 90, max_value=100)
    electricity_rate = get_input("Electricity price ($/kWh)", 0.17)
    solar_yield = get_input("Annual solar production (kWh/kW-year)", 1300)
    panel_wattage = get_input("Solar panel wattage (W)", 400)
    panel_area_sq_ft = get_input("Area of one panel (sq ft)", 21)
    spacing_percent = get_input("Extra roof space for spacing/setbacks (%)", 15, allow_zero=True)
    cost_per_watt = get_input("Solar installation cost ($/W)", 3.00)
    incentive_percent = get_input("Solar incentive (%)", 0, max_value=100, allow_zero=True)
    system_life = get_input("System lifetime (years)", 25)

    # conversions
    charging_efficiency = charging_efficiency_percent / 100
    incentive_rate = incentive_percent / 100
    spacing_factor = 1 + spacing_percent / 100

    # -------------------------------------------------------
    # CALCULATIONS
    # -------------------------------------------------------

    ev_energy = calculate_ev_energy(annual_miles, ev_efficiency)
    wall_energy = calculate_wall_energy(ev_energy, charging_efficiency)
    grid_cost = calculate_grid_cost(wall_energy, electricity_rate)

    solar_size = calculate_solar_size(wall_energy, solar_yield)
    number_of_panels = calculate_number_of_panels(solar_size, panel_wattage)
    installed_capacity = calculate_installed_capacity(number_of_panels, panel_wattage)
    annual_production = calculate_annual_production(installed_capacity, solar_yield)

    panel_area, roof_area = calculate_surface_area(
        number_of_panels, panel_area_sq_ft, spacing_factor
    )

    solar_cost = calculate_solar_cost(installed_capacity, cost_per_watt)
    net_solar_cost = calculate_net_cost(solar_cost, incentive_rate)

    annual_savings = calculate_annual_savings(wall_energy, annual_production, electricity_rate)
    payback_period = calculate_payback(net_solar_cost, annual_savings)
    lifetime_savings = calculate_lifetime_savings(net_solar_cost, annual_savings, system_life)


    print("\n--------------------------------------------")
    print("              RESULTS")
    print("--------------------------------------------")

    print("\nEV ENERGY REQUIREMENTS")
    print(f"Energy used by EV: {ev_energy:,.2f} kWh/year")
    print(f"Electricity required from house: {wall_energy:,.2f} kWh/year")
    print("\nGRID CHARGING")
    print(f"Annual grid charging cost: ${grid_cost:,.2f}")
    print("\nSOLAR SYSTEM")
    print(f"Required solar capacity: {solar_size:.2f} kW")
    print(f"Number of panels required: {number_of_panels}")
    print(f"Actual installed capacity: {installed_capacity:.2f} kW")
    print(f"Expected annual production: {annual_production:,.2f} kWh/year")

    print("\nSURFACE AREA")
    print(
        f"Panel area: {panel_area:,.1f} sq ft "
        f"({panel_area / SQ_FT_PER_SQ_M:,.1f} m²)"
    )
    print(
        f"Roof area needed (with spacing): {roof_area:,.1f} sq ft "
        f"({roof_area / SQ_FT_PER_SQ_M:,.1f} m²)"
    )

    print("\nSOLAR COST")
    print(f"Initial solar installation cost: ${solar_cost:,.2f}")
    print(f"Net cost after incentives: ${net_solar_cost:,.2f}")

    print("\nFINANCIAL RESULTS")
    print(f"Estimated annual electricity savings: ${annual_savings:,.2f}")
    print(f"Simple payback period: {payback_period:.2f} years")

    if payback_period > system_life:
        print("  Note: the system does not pay for itself within its lifetime.")

    print(f"Net savings over {system_life:.0f} years: ${lifetime_savings:,.2f}")

    print("--------------------------------------------")


if __name__ == "__main__":
    main()
