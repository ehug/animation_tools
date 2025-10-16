'''
Title: Timeline-Scrubber tool
Purpose: To move the slider on the timeline left and right without having to repetitiously click a button over and over.
Author: Eric Hug

Last Update: 8/14/25

Demo Code:
import sys
if int(sys.version.split(" ")[0][0]) > 2:
    from importlib import reload
import time_scrubber
reload(time_scrubber)
time_scrubber.start_up()
'''
# ================================================================================================ #
# IMPORTS
import os
import sys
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

# from ui_library.ui_components import grid_graph
# ================================================================================================ #
# VARIABLES
LOG = logging.getLogger(__name__)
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
        if each.objectName() == "TimeScrubberTool":
            each.deleteLater()
    tool = TimeScrubberTool(parent=win)
    tool.resize(width, height)
    tool.show()

    return tool

def get_maya_main_window():
    '''Locates Main Window, so we can parent our tool to it.'''
    maya_window_ptr = OpenMayaUI.MQtUtil.mainWindow()

    return wrapInstance(int(maya_window_ptr), QtWidgets.QWidget)


# ================================================================================================ #
# CLASSES
class TimeScrubberTool(QtWidgets.QWidget):
    def __init__(self, parent=None, currentTab=1):
        super(TimeScrubberTool, self).__init__(parent=parent)
        # self.setStyleSheet(STYLESHEET)
        # ----------- #
        # Base Window #
        # ----------- #
        self.setWindowTitle("Time-Scrubber Tool")
        self.setObjectName("TimeScrubberTool")
        self.main_layout = QtWidgets.QVBoxLayout()
        self.main_layout.setSpacing(6)
        self.setLayout(self.main_layout)
        # Timers
        self.l_timer = QtCore.QTimer()
        self.l_timer.setInterval(24)
        # print(self.l_timer.isSingleShot())
        self.r_timer = QtCore.QTimer()
        self.r_timer.setInterval(24)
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
        # # -------------------- # #
        # # Scrub Buttons Widget # #
        # # -------------------- # #
        self.scrub_widget = QtWidgets.QWidget()
        self.scrub_hLayout = QtWidgets.QHBoxLayout()
        self.left_btn = QtWidgets.QPushButton("<--")
        self.right_btn = QtWidgets.QPushButton("-->")
        self.left_btn.setStyleSheet(STYLESHEET)
        self.right_btn.setStyleSheet(STYLESHEET)

        self.scrub_hLayout.setSpacing(24)
        self.scrub_widget.setLayout(self.scrub_hLayout)
        self.scrub_hLayout.addWidget(self.left_btn)
        self.scrub_hLayout.addWidget(self.right_btn)
        self.left_btn.pressed.connect(self.l_on_press)
        self.right_btn.pressed.connect(self.r_on_press)
        self.left_btn.released.connect(self.l_on_release)
        self.right_btn.released.connect(self.r_on_release)

        self.l_timer.timeout.connect(self.change_time_neg)
        self.r_timer.timeout.connect(self.change_time)
        
        # ------------------------------- #
        # Assemble Widgets to Main Layout #
        # ------------------------------- #
        self.main_layout.addWidget(self.menu_bar)
        self.main_layout.addWidget(self.scrub_widget)
        # -------------------- #
        # Finalize UI Settings #
        # -------------------- #
        self.setWindowFlags(QtCore.Qt.Window)

    def l_on_release(self):
        self.l_timer.stop()

    def l_on_press(self):
        self.l_timer.start()

    def r_on_release(self):
        self.r_timer.stop()

    def r_on_press(self):
        self.r_timer.start()

    def change_time(self, add_frames=1):
        '''Allows the current frame to be changed to a different point on the timeline
        Parameters:
            add_frames: the number of frames to move the time slider over by.
                        *Note: positive number moves slider to the right, negative to the left.
        '''
        cur_time = cmds.currentTime(query=True)
        cmds.currentTime(cur_time + add_frames, edit=True)

    def change_time_neg(self):
        '''Allows the current frame to be changed to a different point on the timeline
        Parameters:
            add_frames: the number of frames to move the time slider over by.
                        *Note: positive number moves slider to the right, negative to the left.
        '''
        cur_time = cmds.currentTime(query=True)
        cmds.currentTime(cur_time - 1, edit=True)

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
            Left/Right for changing which attribute is being modified. 
            Up/Down applies transformation to selected attribute.
        '''
        # Left Arrow Key
        if event.key() == QtCore.Qt.Key_Left:
            self.change_time(add_frames=-1)
            self.left_btn.setStyleSheet(PRESSED_STYLESHEET)
        # Right Arrow Key
        if event.key() == QtCore.Qt.Key_Right:
            self.change_time(add_frames=1)
            self.right_btn.setStyleSheet(PRESSED_STYLESHEET)

    def keyReleaseEvent(self, event):
        '''Returns buttons to original color when keyboard key is let go.'''
        self.left_btn.setStyleSheet(STYLESHEET)
        self.right_btn.setStyleSheet(STYLESHEET)


class InstructionsWidget(QtWidgets.QDialog):
    def __init__(self, parent=None):
        '''Creates a widget with instructions on how to use the main tool.
        '''
        super(InstructionsWidget, self).__init__(parent=parent)
                             
        self.instructions = '''Instructions: Either press/hold a button or
associated arrow-key on your keyboard to scrub
left and right in the timeline.'''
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