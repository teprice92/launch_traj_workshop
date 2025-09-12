import curses

import src.launch

if __name__ == "__main__":
    curses.wrapper(src.launch.main)