from src import algorithms
from src.rocket import Rocket


def test_perform_safety_check():
    rocket = Rocket("Unit_Rocket", 0, 0)

    #########################
    # Off-Nominal Tests
    #########################
    # Test 1: Rocket is on the ground, not powered up, no battery power, and not fueled up to 100%
    # Should return False
    assert not algorithms.perform_safety_check(rocket)

    # Test 2: Rocket is on the ground, powered up, no battery power, and not fueled up to 100%
    # Should return False
    rocket.is_powered = True
    assert not algorithms.perform_safety_check(rocket)

    # Test 3: Rocket is not on the ground, powered up, and fueled up to 100%
    # Should return False
    rocket.y = 1
    assert not algorithms.perform_safety_check(rocket)

    #########################
    # Nominal Test
    #########################
    # Test 4: Rocket is on the ground, powered up, on battery power, and fueled up to 100%
    # Should return True
    rocket.y = 0
    algorithms.power_rocket(rocket)
    algorithms.fuel_rocket(rocket)
    algorithms.switch_to_internal_power(rocket)
    assert algorithms.perform_safety_check(rocket)

def test_fuel_rocket():
    rocket = Rocket("Unit_Rocket", 0, 0)

    assert rocket.fuel_level == 0

    algorithms.fuel_rocket(rocket)

    assert rocket.fuel_level == 100

def test_power_rocket():
    rocket = Rocket("Unit_Rocket", 0, 0)

    assert not rocket.is_powered

    algorithms.power_rocket(rocket)

    assert rocket.is_powered

def test_switch_to_internal_power():
    rocket = Rocket("Unit_Rocket", 0, 0)

    assert not rocket.batt_power

    algorithms.switch_to_internal_power(rocket)

    assert rocket.batt_power

def test_deploy_payload():
    rocket = Rocket("Unit_Rocket", 0, 0)

    rocket.x = 0
    rocket.y = 0

    assert not rocket.deployed_payload

    algorithms.deploy_payload(rocket)

    #########################
    # Off-Nominal Tests
    #########################
    # Test 1: Verify that when the rocket is not in the correct position the payload is not deployed
    assert not rocket.deployed_payload

    #########################
    # Nominal Test
    #########################
    # Test 2: Verify that when the rocket is in the correct position the payload is deployed
    rocket.x = 50
    rocket.y = -50
    algorithms.deploy_payload(rocket)

    assert rocket.deployed_payload

    # Test 3: Verify that the deployed payload location was updated
    assert rocket.payload_x == 50
    assert rocket.payload_y == -50