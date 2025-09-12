import curses
import time
import math

import src.algorithms as algorithms
from src.rocket import Rocket

NUM_TICKS = 100 # These ticks represent .1 seconds. NUM_TICKS ticks = 10 seconds

def draw_intro_screen(stdscr):
    # Clear the screen
    stdscr.clear()

    rocket = [
    "LAUNCHER TRAJECTORY SIMULATOR",
    "",     
    "   created by: Taylor Price   ",
    "         version 1.0   ",
    "",
    "          ^         ",
    "         / \         ",
    "        /   \        ",
    "       /     \       ",
    "       |_____|       ",
    "       |     |       ",
    "       |     |       ",
    "       |  T  |       ", 
    "       |  E  |       ",
    "       |  S  |       ",
    "       |  T  |       ",
    "       |  E  |       ",
    "       |  R  |       ",
    "       |     |       ",
    "       |_____|       ",
    "       |     |       ",
    "       |     |       ", 
    "       |     |       ", 
    "       |     |       ",  
    "       |     |       ",
    "       |     |       ", 
    "       /_____\       ",
    "         |||         ",
    "        (   )        ",
    "       ((   ))       ",
    "      (((   )))      ",
    "     ((((   ))))     ",
    ]

    for i in range(len(rocket)):
        # If the terminal window is too small, then just draw what we can
        if i >= stdscr.getmaxyx()[0]:
            break
        stdscr.addstr(i, stdscr.getmaxyx()[1] // 2 - (len(rocket[i]) // 2), rocket[i])
    stdscr.refresh()

    # Have intro screen show for 4 seconds
    time.sleep(2)

    stdscr.clear()

def draw_graph(stdscr, y_label, x_label, rocket : Rocket):
    # Graph Grid Coordinates
    start_y = 3
    end_y = stdscr.getmaxyx()[0] - 3
    start_x = len(y_label) + 2
    end_x = stdscr.getmaxyx()[1]
    # Draw the grid
    for i in range(start_y, end_y):
        stdscr.addstr(i, len(y_label) + 1, "|")
    
    for i in range(start_x, end_x):
        stdscr.addstr(stdscr.getmaxyx()[0]-3, i, "-")

    # Get screen scale factors for x
    x_scale_factor = (end_x - start_x - 2) / NUM_TICKS 
    
    # Draw the labels
    stdscr.addstr(stdscr.getmaxyx()[0] // 2, 0, y_label)
    stdscr.addstr(stdscr.getmaxyx()[0]-2, stdscr.getmaxyx()[1] // 2, x_label)

    # Draw the rocket
    rocket_x = math.floor((rocket.x * x_scale_factor) + (len(y_label) + 2))
    rocket_y = int(math.sin(rocket.y * math.pi/NUM_TICKS) * (stdscr.getmaxyx()[0] - 8)) + (stdscr.getmaxyx()[0] - 4) # Allow room for label, grid, and status line
    if rocket.terminated:
        stdscr.addstr(rocket_y, rocket_x, "💥")
    else:
        stdscr.addstr(rocket_y, rocket_x, "🚀")

    if rocket.deployed_payload:
        payload_x = math.floor((rocket.payload_x * x_scale_factor) + (len(y_label) + 2))
        payload_y = int(math.sin(rocket.payload_y * math.pi/NUM_TICKS) * (stdscr.getmaxyx()[0] - 8)) + (stdscr.getmaxyx()[0] - 4) # Allow room for label, grid, and status line
        stdscr.addstr(payload_y, payload_x, "📦")

def main(stdscr):
    # Hide the curser
    curses.curs_set(0)

    stdscr.clear()

    # Draw the intro screen
    draw_intro_screen(stdscr)

    # Mission Time starts at -5 seconds before lift-off
    mission_time = -5.0

    # Set the initial position of the rocket
    y_label = "Altitude"
    x_label = "Time"
    title = "LAUNCH TRAJECTORY SIMULATION"
    rocket = Rocket("Rocket", 0, 0)

    # Now animate the trajectory
    stdscr.addstr(0, stdscr.getmaxyx()[1] // 2 - (len(title) // 2), title)
    mission_time_lbl = f"Mission Time: {mission_time:.1f} seconds"
    stdscr.addstr(0, stdscr.getmaxyx()[1] // 2 - (len(mission_time_lbl) // 2), mission_time_lbl)

    # Draw the initial graph
    draw_graph(stdscr, y_label, x_label, rocket)
    stdscr.refresh()

    # Wait for countdown to reach 0
    while mission_time < 0:
        stdscr.clear()
        stdscr.addstr(0, (stdscr.getmaxyx()[1] // 2) - (len(title) // 2), title)
        mission_time_lbl = f"Mission Time: {mission_time:.1f} seconds"
        stdscr.addstr(1, stdscr.getmaxyx()[1] // 2 - (len(mission_time_lbl) // 2), mission_time_lbl)
        draw_graph(stdscr, y_label, x_label, rocket)
        stdscr.refresh()

        if mission_time < -4.9:
            # Fuel the rocket
            algorithms.fuel_rocket(rocket)
        elif mission_time < -3.9:
            # Apply power to the rocket
            algorithms.power_rocket(rocket)
        elif mission_time < -2.9:
            # Switch vehicle to internal power
            algorithms.switch_to_internal_power(rocket)

        time.sleep(0.1)
        mission_time += 0.1

    check_passed = algorithms.perform_safety_check(rocket)

    if check_passed:
        # Animate the trajectory
        for i in range(NUM_TICKS):
            stdscr.clear()
            mission_time += 0.1
            stdscr.addstr(0, stdscr.getmaxyx()[1] // 2 - (len(title) // 2), title)
            mission_time_lbl = f"Mission Time: {mission_time:.1f} seconds"
            stdscr.addstr(1, stdscr.getmaxyx()[1] // 2 - (len(mission_time_lbl) // 2), mission_time_lbl)
            rocket.y -= 1
            rocket.x += 1
            
            # Check if the rocket has reached the right location and deploy payload
            algorithms.deploy_payload(rocket)

            # Draw the trajectory
            draw_graph(stdscr, y_label, x_label, rocket)
            stdscr.refresh()
            time.sleep(0.1)
        
        if rocket.deployed_payload:
            success_msg = "*** Rocket successfully launched the payload! Mission Complete! ***"
            stdscr.addstr(1, stdscr.getmaxyx()[1] // 2 - (len(success_msg) // 2), success_msg)
            stdscr.refresh()
        elif rocket.terminated:
            fail_msg = "!!!!Rocket had failure during flight. Mission Failed!!!!"
            stdscr.addstr(1, stdscr.getmaxyx()[1] // 2 - (len(fail_msg) // 2), fail_msg)
            stdscr.refresh()
        else:
            fail_msg = "!!!!Rocket did not deploy payload. Mission Failed!!!!"
            stdscr.addstr(1, stdscr.getmaxyx()[1] // 2 - (len(fail_msg) // 2), fail_msg)
            stdscr.refresh()
    else:
        stdscr.clear()
        # terminate rocket
        rocket.terminated = True
        draw_graph(stdscr, y_label, x_label, rocket)
        stdscr.addstr(0, stdscr.getmaxyx()[1] // 2 - (len(title) // 2), title)
        fail_msg = "!!!!Rocket is not safe to launch. Mission Failed!!!!"
        stdscr.addstr(1, stdscr.getmaxyx()[1] // 2 - (len(fail_msg) // 2), fail_msg)
        stdscr.refresh()

    # Wait for the user to press any key
    stdscr.getkey()

