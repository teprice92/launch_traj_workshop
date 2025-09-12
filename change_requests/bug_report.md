# Change Request
<strong>Type: </strong>Bug Report

## Description
I was trying to use the application to test my new trajectory inputs, but the simulator keeps failing to launch the rocket when mission time reaches 0.0.

I've double checked my input files and they are all correct, so this has to be the simulators fault.

Please fix this bug so I can get my sim results!

## Done Criteria
The following criteria must be met to close out this change request:
* The <strong>test_perform_safety_check</strong> unit test should pass.
* The simulator should not display ```Rocket is not safe to launch. Mission Failed``` and get past mission time 0.0.
* Fellow programmer should review the changes and approve them.

## Objective Evidence
Please attach the following:
* Screenshot showing all unit tests have passed.
* Screenshot showing that the mission time went past 0.0 and the error message in Done Criteria was not displayed.
* Sign-off from fellow programmer that reviewed and approves of the changes.