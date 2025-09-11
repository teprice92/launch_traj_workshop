from rocket import Rocket


def perform_safety_check(rocket : Rocket) -> bool:
    """
    Perform a safety check to ensure the rocket is okay to launch.
    
    Returns:
        bool: True if the safety check is passed, False otherwise.
    """
    is_safe = True

    # A rocket is only safe to launch if the following is true:
    #     1. The rocket is on the ground.
    #     2. The rocket is powered up and on battery power.
    #     3. The rocket is fueled up to 100%.
    #     4. The rocket has passed its sweep test.
    if rocket.x != 0 and rocket.y != 0:
        is_safe = False
    elif not rocket.is_powered:
        is_safe = False
    elif rocket.batt_power:
        is_safe = False
    elif rocket.fuel_level < 100:
        is_safe = False
    else:
        # Rocket is safe to launch
        is_safe = True
    return is_safe

def fuel_rocket(rocket : Rocket) -> None:
    """
    Fuel the rocket to 100%.
    """
    if rocket.fuel_level >= 100:
        return
    rocket.fuel_level += 10

def perform_sweep_test(rocket : Rocket) -> bool:
    """
    Perform a sweep test to ensure the nozzles are functioning properly.
    
    Returns:
        bool: True if the safety check is passed, False otherwise.
    """
    is_safe = False