import curses
import time
import math

import algorithms
from rocket import Rocket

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
        stdscr.addstr(i, 0, rocket[i])
    stdscr.refresh()

    # Have intro screen show for 4 seconds
    time.sleep(4)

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

    # Draw the labels
    stdscr.addstr(stdscr.getmaxyx()[0] // 2, 0, y_label)
    stdscr.addstr(stdscr.getmaxyx()[0]-2, stdscr.getmaxyx()[1] // 2, x_label)

    # Draw the rocket
    rocket_x = rocket.x + (len(y_label) + 2)
    rocket_y = int(math.sin(rocket.y * math.pi/20) * (stdscr.getmaxyx()[0] -4)) + (stdscr.getmaxyx()[0] - 4) # Allow room for label, grid, and status line
    if rocket.terminated:
        stdscr.addstr(rocket_y, rocket_x, "💥")
    else:
        stdscr.addstr(rocket_y, rocket_x, "🚀")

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
        time.sleep(0.1)
        mission_time += 0.1

    #check_passed = algorithms.perform_safety_check(rocket)
    check_passed = True

    if check_passed:
        # Animate the trajectory
        for i in range(20):
            stdscr.clear()
            mission_time += 0.1
            stdscr.addstr(0, stdscr.getmaxyx()[1] // 2, title)
            mission_time_lbl = f"Mission Time: {mission_time:.1f} seconds"
            stdscr.addstr(1, stdscr.getmaxyx()[1] // 2 - (len(mission_time_lbl) // 2), mission_time_lbl)
            rocket.y -= 1
            rocket.x += 1
            draw_graph(stdscr, y_label, x_label, rocket)
            stdscr.refresh()
            time.sleep(0.1)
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


curses.wrapper(main)
