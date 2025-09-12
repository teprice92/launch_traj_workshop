# Launch Trajectory Workshop
A fun little exercise application with known errors to help excite high school or early developers into the world of software engineering.

It also helps focus on the process of software development instead of just solve the problem. The software development process is rarely taught in schools and can be a shock when entering the world of software engineering.

Includes two sample <strong>Change Requests</strong> asking students to fix a bug and also to finish implmentation of a payload deployment. Unit tests are pre-written so this should be a test from red to green exercise.

## Requirements
The following is required to execute this application.
* Python 3.x
* curses module 
    * On Windows `pip install windows-curses`
    * On Linux, use repo command to install the curses library
* pytest
    * On Windows `pip install pytest`
    * On Linux `pip3 install pytest`

### Recommendations
Recommend using this in VS Code as this is supposed to be a learning tool. The .vscode/launch.json file is included so newer developers can just pull this project into VS Code and attempt the exercise.

In VS Code install the following extension:
* Python

Also recommend making the terminal window a little larger in VS Code when running so you get the optimal experience during the launch 🚀.

## Exercise
Have students open the project in VS Code and then have them work to complete the provided Change Requests. 

To close out the Change Requests the students must show a screenshot of the Success message upon launching and verify that all unit tests pass via pytest and have one of their fellow classmates review there changes and sign off.

The only files the students should need to view/modify is the src/algorithms.py and tests/test_algorithms.py files.