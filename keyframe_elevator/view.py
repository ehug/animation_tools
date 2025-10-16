'''
Title: Keyframe-Elevator Tool
Purpose: To move selected keyframes up and down in the graph editor without having to repetitiously click a button over and over.
Author: Eric Hug

Last Update: 8/14/25

Demo Code:
import sys
if int(sys.version.split(" ")[0][0]) > 2:
    from importlib import reload
import keyframe_elevator
reload(keyframe_elevator)
keyframe_elevator.start_up()
'''
# ================================================================================================ #
# IMPORTS
import os
import sys
import json
import logging
from importlib import reload
from functools import partial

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

from keyframe_elevator import core
reload(core)

# ================================================================================================ #
# VARIABLES
LOG = logging.getLogger(__name__)
PREVIOUS_INCREMENT_FILE = os.path.join(os.path.expanduser('~'), "Documents/maya/scripts/.key_elevator").replace("\\", "/")
MENUBAR_STYLESHEET_ACTIVE = '''
QMenuBar {
    background: rgb(55,55,55);
    color: lightgrey;
}
'''
STYLESHEET = '''
QPushButton {
    background: #555;
    border: 0px solid #333;
    font-size: 12pt;
    font-weight: 600;
    color: lightgrey;
}

QPushButton:hover {
    color: lightgrey;
    background: rgb(100, 100, 100);
}
QPushButton:pressed {
    color: white;
    background: rgb(180, 180, 180);
}
'''
PRESSED_STYLESHEET = '''
QPushButton {
    color: white;
    background: rgb(180, 180, 180);
    border: 0px solid #333;
    font-size: 12pt;
    font-weight: 600;
}
'''
# ================================================================================================ #
# FUNCTIONS

def start_up(width=300, height=100):
    '''Start Function for user to run the tool.'''
    win = get_maya_main_window()
    for each in win.findChildren(QtWidgets.QWidget):
        if each.objectName() == "KeyframeElevator":
            each.deleteLater()
    tool = KeyframeElevator(parent=win)
    tool.resize(width, height)
    tool.show()

    return tool

def get_maya_main_window():
    '''Locates Main Window, so we can parent our tool to it.'''
    maya_window_ptr = OpenMayaUI.MQtUtil.mainWindow()

    return wrapInstance(int(maya_window_ptr), QtWidgets.QWidget)


# ================================================================================================ #
# CLASSES
class KeyframeElevator(QtWidgets.QWidget):
    def __init__(self, parent=None, currentTab=1):
        super(KeyframeElevator, self).__init__(parent=parent)
        # self.setStyleSheet(STYLESHEET)
        self.saved_data = dict(increment = 1.0)
        # ----------- #
        # Base Window #
        # ----------- #
        self.setWindowTitle("Keyframe Elevator Tool")
        self.setObjectName("KeyframeElevator")
        self.main_layout = QtWidgets.QVBoxLayout()
        self.main_layout.setSpacing(6)
        self.setLayout(self.main_layout)
        # ----- #
        # Menus #
        # ----- #
        self.menu_bar = QtWidgets.QMenuBar()
        self.menu_actions_dict = {"Help"   : [QtWidgets.QMenu("Help"),
                                              {"Instructions" : [QAction("Instructions"), self.display_instructions]}
                                             ]
                                 }
        self.build_menu(menu=self.menu_bar, menu_items=self.menu_actions_dict)
        self.menu_bar.setStyleSheet(MENUBAR_STYLESHEET_ACTIVE)
        # ---------- #
        # Components #
        # ---------- #
        # # ------ # #
        # # Timers # #
        # # ------ # #
        self.up_timer = QtCore.QTimer()
        self.up_timer.setInterval(50)
        self.down_timer = QtCore.QTimer()
        self.down_timer.setInterval(50)
        # # ----------------- # #
        # # Increments Widget # # 
        # # ----------------- # #
        self.increments_widget = QtWidgets.QWidget()
        self.increments_hLayout = QtWidgets.QHBoxLayout()
        self.inc_label = QtWidgets.QLabel("Increment:")
        self.spinbox =  QtWidgets.QDoubleSpinBox()
        self.deselect_btn = QtWidgets.QPushButton("Deselect")
        self.deselect_btn.clicked.connect(self.deselect)
        self.spinbox.setDecimals(3)
        self.spinbox.setValue(1.0)
        self.spinbox.setMinimum(0.001)
        self.spinbox.setMaximum(100)
        self.increments_widget.setLayout(self.increments_hLayout)
        self.increments_hLayout.addWidget(self.inc_label)
        self.increments_hLayout.addWidget(self.spinbox)
        self.increments_hLayout.addWidget(self.deselect_btn)
        # # -------------------- # #
        # # Scrub Buttons Widget # #
        # # -------------------- # #
        self.scrub_widget = QtWidgets.QWidget()
        self.elevator_vLayout = QtWidgets.QVBoxLayout()
        self.up_btn = QtWidgets.QPushButton("^\n|\n|")
        self.down_btn = QtWidgets.QPushButton("|\n|\nV")
        self.up_btn.setStyleSheet(STYLESHEET)
        self.down_btn.setStyleSheet(STYLESHEET)

        self.elevator_vLayout.setSpacing(24)
        self.scrub_widget.setLayout(self.elevator_vLayout)
        self.elevator_vLayout.addWidget(self.up_btn)
        self.elevator_vLayout.addWidget(self.down_btn)
        self.up_btn.pressed.connect(self.up_on_press)
        self.down_btn.pressed.connect(self.down_on_press)
        self.up_btn.released.connect(self.up_on_release)
        self.down_btn.released.connect(self.down_on_release)

        self.up_timer.timeout.connect(core.elevate_keyframes)
        self.down_timer.timeout.connect(partial(core.elevate_keyframes, -1))
        
        # ------------------------------- #
        # Assemble Widgets to Main Layout #
        # ------------------------------- #
        self.main_layout.addWidget(self.menu_bar)
        self.main_layout.addWidget(self.increments_widget)
        self.main_layout.addWidget(self.scrub_widget)
        # -------------------- #
        # Finalize UI Settings #
        # -------------------- #
        self.setWindowFlags(QtCore.Qt.Window)
        self.setFocus()
        self.load_previous_settings()


    def up_on_release(self):
        '''When hotkey is released'''
        self.up_timer.stop()

    def up_on_press(self):
        '''when hotkey is pressed'''
        self.up_timer.start()

    def down_on_release(self):
        '''When hotkey is released'''
        self.down_timer.stop()

    def down_on_press(self):
        '''when hotkey is pressed'''
        self.down_timer.start()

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
                                valueChange=self.spinbox.value()*mult, 
                                time=(key,key))

    def deselect(self):
        '''Deselects the textfield of the spinbox in order to allow functionality of the primary up and down buttons in the ui'''
        line_edit = self.spinbox.findChild(QtWidgets.QLineEdit) 
        if line_edit:
            line_edit.deselect()
        self.setFocus()

    def build_menu(self, menu=QtWidgets.QMenu(), menu_items={}):
        '''Create the menus at the top of the tool window.
            Parameters:
                        menu       : Menu for all menu items to be stored under. For initial setup, you want to set menu equal to a QMenuBar()
                        menu_items : Dictionary with structure for assembling all menus, submenus, actions, etc. to the "menu" parameter
                                    Format:
                                            {"QMenu_name"   : [QMenu("QMenu_Name"),
                                                               {"QAction_name" : [QAction("QAction_name"), function to trigger],
                                                                "QAction_name" : [QAction("QAction_name"), function to trigger],
                                                                etc.}],
                                             "QAction_name" : [QAction("QAction_name"), function to trigger],
                                              etc.
                                            }
        '''
        for key, val in menu_items.items():
            if isinstance(val[0], QtWidgets.QMenu):
                menu.addMenu(val[0])
                self.build_menu(menu=val[0], menu_items=val[1])
            else:
                menu.addAction(val[0])
                if val[1] == "separator":
                    val[0].setSeparator(True)
                else:
                    val[0].triggered.connect(val[1])

    def display_instructions(self):
        '''Creates Popup Window with an explanation for how to use the tool'''
        main_window = self
        instructions_popup = InstructionsWidget(parent=main_window)
        instructions_popup.move(main_window.width()+main_window.x(), main_window.y()) # Put window next to tool's main ui
        instructions_popup.resize(0,0) # Shrink window to smallest size possible
        instructions_popup.show()

        return instructions_popup
    
    def keyPressEvent(self,event):
        '''Settings for arrow keys. 
        NOTES:
            Up/Down for changing select keyframes' values. 
        '''
        # Up Arrow Key
        if event.key() == QtCore.Qt.Key_Up:
            core.elevate_keyframes()
            self.up_btn.setStyleSheet(PRESSED_STYLESHEET)
        # Down Arrow Key
        if event.key() == QtCore.Qt.Key_Down:
            core.elevate_keyframes(-1)
            self.down_btn.setStyleSheet(PRESSED_STYLESHEET)
        # Reset focus from spinbox to tool's main widget
        if event.key() == QtCore.Qt.Key_Tab:
            line_edit = self.spinbox.findChild(QtWidgets.QLineEdit) 
            if line_edit:
                line_edit.deselect()
                self.setFocus()

    def keyReleaseEvent(self, event):
        '''Returns buttons to original color when keyboard key is let go.'''
        self.up_btn.setStyleSheet(STYLESHEET)
        self.down_btn.setStyleSheet(STYLESHEET)

    def load_previous_settings(self):
        '''Load the data for setting the increment value in the tool. 
        This is to avoid having the user resetting the value to a 
        desired value every time they open and close the tool.'''
        # If file containing value from previous use does not exist, create it.
        if not os.path.isfile(PREVIOUS_INCREMENT_FILE):
            with open(PREVIOUS_INCREMENT_FILE, 'w') as fp:
                json.dump(self.saved_data, fp, indent=4)
        else:
            with open(PREVIOUS_INCREMENT_FILE) as path_memory:
                self.saved_data = json.load(path_memory)

        self.spinbox.setValue(self.saved_data["increment"])

    def closeEvent(self, event):
        '''Save the increment info so it can be called upon when the tool is loaded again, 
           or if/when hotkeys used without tool ui'''
        self.saved_data["increment"] = self.spinbox.value()
        with open(PREVIOUS_INCREMENT_FILE, 'w') as fp:
            json.dump(self.saved_data, fp, indent=4)
        cmds.evalDeferred("import importlib; from keyframe_elevator import core; importlib.reload(core)")


class InstructionsWidget(QtWidgets.QDialog):
    def __init__(self, parent=None):
        '''Creates a widget with instructions on how to use the main tool.
        '''
        super(InstructionsWidget, self).__init__(parent=parent)
                             
        self.instructions = '''Instructions: 
\t1. Select keyframes in the graph editor.
\t2. Either press/hold a button or associated arrow-key 
\t    on your keyboard to slide selected keyframes up or down 
\t    in value on the timeline.
*Note: To deselect the Increment Widget's spinbox value, press \"Tab\"
\ton your keyboard.'''
        self.main_layout = QtWidgets.QVBoxLayout()
        self.main_layout.setAlignment(QtCore.Qt.AlignTop)
        self.main_layout.setSpacing(6)
        self.main_layout.setContentsMargins(6, 6, 6, 6)
        self.setLayout(self.main_layout)
        self.instructions_label = QtWidgets.QLabel(self.instructions)
        self.main_layout.addWidget(self.instructions_label)
        self.setWindowModality(QtCore.Qt.NonModal)
        self.setWindowFlags(self.windowFlags() | QtCore.Qt.WindowStaysOnTopHint)
        self.setWindowTitle('Timeline-Scrubber Instructions')