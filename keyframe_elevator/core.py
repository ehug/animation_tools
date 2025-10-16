'''
Title: Keyframe-Elevator Tool
Purpose: To move selected keyframes up and down in the graph editor without having to repetitiously click a button over and over.
Author: Eric Hug

Last Update: 8/23/25

Demo Code:
import sys
import sys
if int(sys.version.split(" ")[0][0]) > 2:
    from importlib import reload
from keyframe_elevator import core
reload(core)
core.
core.
core.
'''
# ================================================================================================ #
# IMPORTS
import os
import json
from functools import partial
from importlib import reload

try:
    from PySide2 import QtWidgets, QtCore, QtGui
    from PySide2.QtWidgets import QAction
    from shiboken2 import wrapInstance
except:
    from PySide6 import QtWidgets, QtCore, QtGui
    from PySide6.QtGui import QAction
    from shiboken6 import wrapInstance

from maya import cmds
from maya import OpenMaya
from maya import OpenMayaUI

# ================================================================================================ #
# VARIABLES
PREVIOUS_INCREMENT_FILE = os.path.join(os.path.expanduser('~'), "Documents/maya/scripts/.key_elevator").replace("\\", "/")
saved_data=dict()
# ================================================================================================ #
# FUNCTIONS
def keyframe_up_on_release():
    '''When hotkey is released'''
    up_timer.stop()

def keyframe_up_on_press():
    '''when hotkey is pressed'''
    up_timer.start()

def keyframe_down_on_release():
    '''When hotkey is released'''
    down_timer.stop()

def keyframe_down_on_press():
    '''when hotkey is pressed'''
    down_timer.start()

def elevate_keyframes(mult=1):
    '''Changes the value(s) of the selected keyframe(s) by a specified amount relative to their original value(s)'''
    nodes = cmds.keyframe(cmds.ls(selection=True),
                          query=True,
                          name=True)
    for node in nodes:
        # Get selected keyframes of selected objects
        keyTimes = cmds.keyframe(node,
                                 sl=True,
                                 query=True,
                                 tc=True)
        # Change the values of the selected keyframes
        if keyTimes != None:
            for key in keyTimes:
                cmds.keyframe(node, 
                              edit=True, 
                              relative=True, 
                              option="over", 
                              valueChange=saved_data["increment"]*mult, 
                              time=(key,key))
                
def load_previous_settings():
    '''Load the data for setting the increment value in the tool. 
    This is to avoid having the user resetting the value to a 
    desired value every time they open and close the tool.'''
    # If file containing value from previous use does not exist, create it.
    if not os.path.isfile(PREVIOUS_INCREMENT_FILE):
        x=dict(increment = 1.0)
        with open(PREVIOUS_INCREMENT_FILE, 'w') as fp:
            json.dump(x, fp, indent=4)
    else:
        with open(PREVIOUS_INCREMENT_FILE) as path_memory:
            x = json.load(path_memory)

    return x

def get_maya_main_window():
    '''Locates Main Window, so we can parent our tool to it.'''
    maya_window_ptr = OpenMayaUI.MQtUtil.mainWindow()

    return wrapInstance(int(maya_window_ptr), QtWidgets.QWidget)

# ================================================================================================ #
# START
saved_data = load_previous_settings()
# Delete Existing timers to avoid duplicates
win = get_maya_main_window()
for each in win.findChildren(QtCore.QTimer):
    if each.objectName() == "KeyFrameUpTimer" or each.objectName() == "KeyFrameDownTimer":
        each.deleteLater()

# Create Timers
up_timer = QtCore.QTimer()
up_timer.setObjectName("KeyFrameUpTimer")
up_timer.setInterval(50)
down_timer = QtCore.QTimer()
down_timer.setObjectName("KeyFrameDownTimer")
down_timer.setInterval(50)

# Connect timers to time-scrubbing command (change_time)
up_timer.timeout.connect(elevate_keyframes)
down_timer.timeout.connect(partial(elevate_keyframes, -1))