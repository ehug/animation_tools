'''
Title: Attribute Resetter Tool
Purpose: To reset the attributes of selected objects to 0
Author: Eric Hug

Last Update: 8/23/25

Demo Code:
import sys
if int(sys.version.split(" ")[0][0]) > 2:
    from importlib import reload
from attr_resetter import view
reload(view)
view.start_up()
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

from attr_resetter import core
reload(core)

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
        if each.objectName() == "AttributeResetter":
            each.deleteLater()
    tool = AttributeResetter(parent=win)
    tool.resize(width, height)
    tool.show()

    return tool

def get_maya_main_window():
    '''Locates Main Window, so we can parent our tool to it.'''
    maya_window_ptr = OpenMayaUI.MQtUtil.mainWindow()

    return wrapInstance(int(maya_window_ptr), QtWidgets.QWidget)

# ================================================================================================ #
# CLASSES
class AttributeResetter(QtWidgets.QWidget):
    def __init__(self, parent=None, currentTab=1):
        super(AttributeResetter, self).__init__(parent=parent)
        # self.setStyleSheet(STYLESHEET)
        # ----------- #
        # Base Window #
        # ----------- #
        self.setWindowTitle("Attribute Resetter Tool")
        self.setObjectName("AttributeResetter")
        self.main_layout = QtWidgets.QVBoxLayout()
        self.main_layout.setSpacing(6)
        self.main_layout.setAlignment(QtCore.Qt.AlignCenter)
        self.setLayout(self.main_layout)
        # ---------- #
        # Components #
        # ---------- #
        self.label = QtWidgets.QLabel("These buttons reset the general attributes of your \n" \
                                      "selected objects to their default values (0 and 1).")
        self.label.setAlignment(QtCore.Qt.AlignCenter)
        self.attributes_widget = QtWidgets.QWidget()
        self.attributes_hLayout = QtWidgets.QHBoxLayout()
        self.attributes_widget.setLayout(self.attributes_hLayout)
        self.attr_list = [[["Reset Translations", partial(core.reset_attrs, ["tx", "ty", "tz"], 0)],
                           ["Translate X", partial(core.reset_attrs, ["tx"], 0)],
                           ["Translate Y", partial(core.reset_attrs, ["ty"], 0)],
                           ["Translate Z", partial(core.reset_attrs, ["tz"], 0)]],
                          [["Reset Rotations", partial(core.reset_attrs, ["rx", "ry", "rz"], 0)],
                           ["Rotation X", partial(core.reset_attrs, ["rx"], 0)],
                           ["Rotation Y", partial(core.reset_attrs, ["ry"], 0)],
                           ["Rotation Z", partial(core.reset_attrs, ["rz"], 0)]],
                          [["Reset Scales", partial(core.reset_attrs, ["sx", "sy", "sz"], 1)],
                           ["Scale X", partial(core.reset_attrs, ["sx"], 1)],
                           ["Scale Y", partial(core.reset_attrs, ["sy"], 1)],
                           ["Scale Z", partial(core.reset_attrs, ["sz"], 1)]]
                           ]
        self.attr_btn_dict = {}
        self.widgets_dict = {}
        self.vlayouts_dict = {}
        for each in self.attr_list:
            # Build Button Groups
            num = str(self.attr_list.index(each))
            self.widgets_dict[num] = QtWidgets.QWidget()
            self.vlayouts_dict[num] = QtWidgets.QVBoxLayout()
            self.widgets_dict[num].setLayout(self.vlayouts_dict[num])
            self.vlayouts_dict[num].setContentsMargins(QtCore.QMargins(0,0,0,0))
            self.widgets_dict[num].setFixedWidth(150)
            self.attributes_hLayout.addWidget(self.widgets_dict[num])
            # Build Buttons
            for attr in each:
                self.attr_btn_dict[attr[0]] = QtWidgets.QPushButton(attr[0])
                self.vlayouts_dict[num].addWidget(self.attr_btn_dict[attr[0]])
                self.attr_btn_dict[attr[0]].clicked.connect(attr[1])

        # ------------------------------- #
        # Assemble Widgets to Main Layout #
        # ------------------------------- #
        self.main_layout.addWidget(self.label)
        self.main_layout.addWidget(self.attributes_widget)

        # -------------------- #
        # Finalize UI Settings #
        # -------------------- #
        self.setWindowFlags(QtCore.Qt.Window)