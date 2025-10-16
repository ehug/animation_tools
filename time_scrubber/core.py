'''
Title: Timeline-Scrubber tool
Purpose: To move the slider on the timeline left and right without having to repetitiously click a button over and over.
Author: Eric Hug

Last Update: 8/23/25

Demo Code:
import sys
if int(sys.version.split(" ")[0][0]) > 2:
    from importlib import reload
from time_scrubber import core
reload(core)
core.change_time(add_frames=1) # Move to the right
core.change_time(add_frames=-1) # Move to the left
'''
# ================================================================================================ #
# IMPORTS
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

from time_scrubber import core as t_scrub
# ================================================================================================ #
# FUNCTIONS
def forward_timeline_timer_on_press():
    '''Activate time-scrubber to move forward and repeat hotkey command while held'''
    forward_timeline_timer.start()

def forward_timeline_timer_on_release():
    '''Stops time-scrubbing forward when hotkey is released'''
    forward_timeline_timer.stop()

def backward_timeline_timer_on_press():
    '''Activate time-scrubber to move backward and repeat hotkey command while held'''
    backward_timeline_timer.start()

def backward_timeline_timer_on_release():
    '''Stops time-scrubbing backward when hotkey is released'''
    backward_timeline_timer.stop()

def change_time(add_frames=1):
    '''Allows the current frame to be changed to a different point on the timeline
    Parameters:
        add_frames: the number of frames to move the time slider over by.
                    *Note: positive number moves slider to the right, negative to the left.
    '''
    cur_time = cmds.currentTime(query=True)
    cmds.currentTime(cur_time + add_frames, edit=True)
def neg_change_time(add_frames=-1):
    '''Allows the current frame to be changed to a different point on the timeline
    Parameters:
        add_frames: the number of frames to move the time slider over by.
                    *Note: positive number moves slider to the right, negative to the left.
    '''
    cur_time = cmds.currentTime(query=True)
    cmds.currentTime(cur_time + add_frames, edit=True)

def get_maya_main_window():
    '''Locates Main Window, so we can parent our tool to it.'''
    maya_window_ptr = OpenMayaUI.MQtUtil.mainWindow()

    return wrapInstance(int(maya_window_ptr), QtWidgets.QWidget)

# ================================================================================================ #
# START
# Delete Existing timers to avoid duplicates
win = get_maya_main_window()
for each in win.findChildren(QtCore.QTimer):
    if each.objectName() == "ForwardTimelineTimer" or each.objectName() == "BackwardTimelineTimer":
        each.deleteLater()

# Create Timers
forward_timeline_timer = QtCore.QTimer(parent=win)
forward_timeline_timer.setObjectName("ForwardTimelineTimer")
forward_timeline_timer.setInterval(24)
backward_timeline_timer = QtCore.QTimer(parent=win)
backward_timeline_timer.setObjectName("BackwardTimelineTimer")
backward_timeline_timer.setInterval(24)

# Connect timers to time-scrubbing command (change_time)
forward_timeline_timer.timeout.connect(change_time)
backward_timeline_timer.timeout.connect(neg_change_time)