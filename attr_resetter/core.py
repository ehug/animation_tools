'''
Title: Attribute Resetter Tool
Purpose: To reset the attributes of selected objects to 0 (or 1 if scale is involved)
Author: Eric Hug

Last Update: 8/23/25

Demo Code:
import sys
if int(sys.version.split(" ")[0][0]) > 2:
    from importlib import reload
from attr_resetter import core
reload(core)
core.reset_attrs(attrs=["tx", "ty", "tz"], val=0) # reset translation
core.reset_attrs(attrs=["rx", "ry", "rz"], val=0) # reset rotation
core.reset_attrs(attrs=["sx", "sy", "sz"], val=1) # reset scale
'''
# ================================================================================================ #
# IMPORTS
from importlib import reload
from maya import cmds

# ================================================================================================ #
# FUNCTIONS
def reset_attrs(attrs=[], val=0):
    '''Resets the translation/rotation/scale attributes of selected objects to their default values.
    ex. translate and rotation reset to 0. Scale resets to 1.
    Parameters:
                attrs -- [list of attributes]
                         ex. ["tx", "ty", "tz"] (for resetting all translation attributes)
                val   -- value to reset attributes to. 
    '''
    sel = cmds.ls(selection=True)
    for each in sel:
        for attr in attrs:
            if cmds.attributeQuery(attr, node=each, exists=True): # if attribute exists
                if not cmds.getAttr("{}.{}".format(each, attr), lock=True): # if attribute locked, skip
                    cmds.setAttr("{}.{}".format(each, attr), val)