# calculator.py
# This file contains the logic for calculating ship fuel consumption.
# It is separated from the main app so it's easier to read and test.

def calculate_estimated_fuel(distance_km, speed_knots, ship_type):
    """
    Calculate the estimated fuel consumption based on distance, speed, and ship type.
    
    Parameters:
    - distance_km (float): The distance of the journey in kilometers.
    - speed_knots (float): The speed of the ship in knots.
    - ship_type (str): The type of ship (Cargo, Tanker, Passenger).
    
    Returns:
    - float: Estimated fuel consumption in tons.
    """
    
    # Base fuel consumption rates (tons per km) for different ship types
    base_rates = {
        "Cargo": 0.5,
        "Tanker": 0.8,
        "Passenger": 0.3
    }
    
    # Get the base rate for the selected ship type (default to Cargo if not found)
    base_rate = base_rates.get(ship_type, 0.5)
    
    # Speed factor: Going faster consumes more fuel exponentially
    # Let's say optimal speed is 15 knots. Faster speeds increase fuel usage.
    optimal_speed = 15.0
    speed_factor = (speed_knots / optimal_speed) ** 2
    
    # Calculate total estimated fuel
    estimated_fuel = distance_km * base_rate * speed_factor
    
    # Round to 2 decimal places for neatness
    return round(estimated_fuel, 2)
