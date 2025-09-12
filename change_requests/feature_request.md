# Change Request
<strong>Type: </strong>Feature Request

## Description
In order to show the customer the entire launch simulation we really need to show them where their payload will be deployed along the trajectory.

We had added a <strong>TODO</strong> tag within the src/algorithms.py to implement this. 

This feature request is to implement that TODO. See Done Criteria for expected results.

## Done Criteria
The following criteria must be met to close out this change request:
* When the rocket is at x position 50 and y position -50, the payload should be marked as deployed from the rocket.
    * Additionally, the payload location should be saved. If saved properly it should show up in the launch simulation.
* The <strong>test_deploy_payload</strong> unit test should pass.
* The simulator should not display ```Rocket did not deploy payload. Mission Failed```
* Fellow programmer should review the changes and approve them.

## Objective Evidence
Please attach the following:
* Screenshot showing all unit tests have passed.
* Screenshot showing that the payload 📦 deployed in the simulation.
* Sign-off from fellow programmer that reviewed and approves of the changes.