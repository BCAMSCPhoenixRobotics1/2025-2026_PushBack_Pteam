# ---------------------------------------------------------------------------- #
#                                                                              #
#   Module:       main.py                                                       #
#   Author:       2581P                                                         #
#   Created:      12/8/2025, 4:05:01 PM                                          #
#   Description:  V5 project                                                    #
#                                                                              #
# ---------------------------------------------------------------------------- #

from vex import *

# Global instances
brain = Brain()
controller = Controller()


# ------------------
# Motors and groups
# ------------------

# Left motors
leftBack = Motor(Ports.PORT8, GearSetting.RATIO_18_1, False)
leftMiddle = Motor(Ports.PORT9, GearSetting.RATIO_18_1, True)
leftFront = Motor(Ports.PORT10, GearSetting.RATIO_18_1, True)

leftSide = MotorGroup(leftBack, leftMiddle, leftFront)

# Right motors
rightBack = Motor(Ports.PORT15, GearSetting.RATIO_18_1, True)
rightMiddle = Motor(Ports.PORT16, GearSetting.RATIO_18_1, False)
rightFront = Motor(Ports.PORT17, GearSetting.RATIO_18_1, False)

rightSide = MotorGroup(rightBack, rightMiddle, rightFront)

# Lift motor
liftMotor = Motor(Ports.PORT2, GearSetting.RATIO_36_1, False)

# Intake motor
intakeMotor = Motor(Ports.PORT11, GearSetting.RATIO_6_1, False)

# Drivetrain
chassis = DriveTrain(leftSide, rightSide)

# ----------
# Functions
# ----------

def tankChassis():
    leftStickPos = controller.axis3.position()
    rightStickPos = controller.axis2.position()

    if leftStickPos <= 5 and leftStickPos >= -5:
        leftStickPos = 0

    if rightStickPos <= 5 and rightStickPos >= -5:
        rightStickPos = 0

    leftSide.spin(FORWARD, leftStickPos, PERCENT)
    rightSide.spin(FORWARD, rightStickPos, PERCENT)


def lift():
    if controller.buttonL1.pressing():
        liftMotor.spin(FORWARD, 100, PERCENT)
    elif controller.buttonL2.pressing():
        liftMotor.spin(REVERSE, 100, PERCENT)
    else:
        liftMotor.stop(HOLD)


def intake():
    if controller.buttonR1.pressing():
        intakeMotor.spin(FORWARD, 300, RPM)
    elif controller.buttonR2.pressing():
        intakeMotor.spin(REVERSE, 300, RPM)
    else:
        intakeMotor.stop()


def parkingBrake():
    if controller.buttonRight.pressing():
        leftSide.stop(HOLD)
        rightSide.stop(HOLD)


def pre_auton():
    pass


def autonomous():
    chassis.set_drive_velocity(200, RPM)
    chassis.drive_for(REVERSE, 24.5, INCHES)
    # intakeMotor.spin_for(FORWARD, 10, SECONDS, 600, RPM)
    # chassis.turn_for(LEFT, 90, DEGREES)
    # chassis.drive_for(FORWARD, 73.5, INCHES)


def usercontrol():
    while True:
        tankChassis()
        lift()
        intake()
        parkingBrake()
        wait(20, MSEC)


# -----
# Main
# -----



pre_auton()

# create competition instance
comp = Competition(usercontrol, autonomous)

# actions to do when the program starts
brain.screen.clear_screen()

while True:
    wait(100, MSEC)


