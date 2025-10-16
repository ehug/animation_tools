# Animation Tools

Author: Eric Hug 

## Requirements
* Maya 2022 (with python 3) through 2025

## Installation
* Place individual folders ("attr_resetter", "keyframe_elevator", "timeline_scrubber") into your local "maya/scripts" folder. 
* Open Maya.
* Each tool has it's own start-up code. To run each tool, open Maya's Script Editor. In a Python tab, run the tool using the following python code:

## Tools

**Attribute Resetter:**
* Resets selected objects to their default postion, rotation and/or scale values.

![Tool Preview](attr_resetter/attr_resetter_preview.jpg)
```python
from importlib import reload
from attr_resetter import view
reload(view)
view.start_up()
```

**Keyframe Elevator:**
* Moves selected keyframes in the graph editor up and down by a value the user specifies.

![Tool Preview](keyframe_elevator/keyframe_elevator_preview.jpg)
```python
from importlib import reload
from keyframe_elevator import view
reload(view)
view.start_up()
```

**Timeline Scrubber:**
* Allows the user to scrub back-and-forth in the timeline.

![Tool Preview](time_scrubber/time_scrubber_preview.jpg)
```python
from importlib import reload
from time_scrubber import view
reload(view)
view.start_up()
```

## Hotkeys
If you prefer to have the tools' functionalities assigned as hotkeys, here's code for that too.
Before you run this code for generating hotkeys, please make sure you have a custom hotkey set created in Maya first, or else the code will not work. This is because Maya's default hotkey set doesn't allow the user to change hotkeys. To create a custom hotkey set, go to "Windows" --> "Settings/Preferences" --> "Hotkey Editor". From the editor, you will see the current hotkey set, which will be labeled as "Maya Default". Click the little gear-shaped button to the right, and select "duplicate" in the options. Name this new set whatever you prefer, and you should see it set as the new hotkey set. 
Now that you have a new set, the code can be run in the script editor.


**Attribute Resetter Hotkey Code:**
Current Hotkeys:
* ("Alt" + "Shift" + "W") Reset all **translation** values of selected objects to **0**.
* ("Alt" + "Shift" + "E") Reset all **rotation** values of selected objects to **0**.
* ("Alt" + "Shift" + "R") Reset all **scale** values of selected objects to **1**.
```python
from maya import cmds
# # Reset Translation
cmds.nameCommand("{}NameCommand".format("ResetTranslate"),
                 sourceType="python",
                 annotation='Resets Translation Values of selected objects',
                 command='python("from attr_resetter import core;core.reset_attrs(attrs=[\'tx\', \'ty\', \'tz\'], val=0)")')
cmds.hotkey(keyShortcut='W', 
            name="{}NameCommand".format("ResetTranslate"),
            sht=True, alt=True)

# # Reset Rotation
cmds.nameCommand("{}NameCommand".format("ResetRotation"),
                 sourceType="python",
                 annotation='Resets Rotation Values of selected objects',
                 command='python("from attr_resetter import core;core.reset_attrs(attrs=[\'rx\', \'ry\', \'rz\'], val=0)")')
cmds.hotkey(keyShortcut='E', 
            name="{}NameCommand".format("ResetRotation"),
            sht=True, alt=True)

# # Reset Scale
cmds.nameCommand("{}NameCommand".format("ResetScale"),
                 sourceType="python",
                 annotation='Resets Scale Values of selected objects',
                 command='python("from attr_resetter import core;core.reset_attrs(attrs=[\'sx\', \'sy\', \'sz\'], val=1)")')
cmds.hotkey(keyShortcut='R', 
            name="{}NameCommand".format("ResetScale"),
            sht=True, alt=True)
```
**Keyframe Elevator Hotkey Code:**
Current Hotkeys:
* ("Ctrl" + "Shift" + "Up Arrow") Moves selected keyframes in graph editor **upward**.
* ("Ctrl" + "Shift" + "Down Arrow") Moves selected keyframes in graph editor **downward**.

Important Notes: 

**1.** The hotkeys will only work after you have run the tool with the start-up code for the very first time.

**2.** The amount attribute values change per press of the keyboard can only be modified through the tool directly.
```python
from maya import cmds
# # Selected Keyframe(s) Move Up
# When hotkey is pressed
cmds.nameCommand("{}NameCommand".format("MoveKeyframesUpPress"),
                 sourceType="python",
                 annotation='Move selected keyframes up in value while hotkey is held.',
                 command='python("from keyframe_elevator import core as key_elv;key_elv.keyframe_up_on_press();")')
# When hotkey is released
cmds.nameCommand("{}NameCommand".format("MoveKeyframesUpRelease"),
                 sourceType="python",
                 annotation='Stops the selected keyframes from moving up in value when hotkey is released.',
                 command='python("from keyframe_elevator import core as key_elv;key_elv.keyframe_up_on_release();")')
# Hotkey Creation command
cmds.hotkey(keyShortcut='Up', 
            name="{}NameCommand".format("MoveKeyframesUpPress"), 
            releaseName="{}NameCommand".format("MoveKeyframesUpRelease"),
            ctl=True,
            sht=True)

# # Selected Keyframe(s) Move Down
# When hotkey is pressed
cmds.nameCommand("{}NameCommand".format("MoveKeyframesDownPress"),
                 sourceType="python",
                 annotation='Move selected keyframes down in value while hotkey is held.',
                 command='python("from keyframe_elevator import core as key_elv;key_elv.keyframe_down_on_press();")')
# When hotkey is released
cmds.nameCommand("{}NameCommand".format("MoveKeyframesDownRelease"),
                 sourceType="python",
                 annotation='Stops the selected keyframes from moving down in value when hotkey is released.',
                 command='python("from keyframe_elevator import core as key_elv;key_elv.keyframe_down_on_release();")')
# Hotkey Creation command
cmds.hotkey(keyShortcut='Down', 
            name="{}NameCommand".format("MoveKeyframesDownPress"), 
            releaseName="{}NameCommand".format("MoveKeyframesDownRelease"),
            ctl=True,
            sht=True)
```

**Timeline Scrubber Hotkey Code:**
Current Hotkeys:
* ("Ctrl" + "Shift" + "Right Arrow") Moves current frame in timeline **forward**.
* ("Ctrl" + "Shift" + "Left Arrow") Moves current frame in timeline **backward**.
```python
from maya import cmds
# # Time Scrub Forward
# When hotkey is pressed
cmds.nameCommand("{}NameCommand".format("TimeScrubForwardPress"),
                                         sourceType="python",
                                         annotation='Move slider forward on the timeline while holding hotkey.',
                                         command='python("from time_scrubber import core as t_scrub;t_scrub.forward_timeline_timer_on_press();")')
# When hotkey is released
cmds.nameCommand("{}NameCommand".format("TimeScrubForwardRelease"),
                                         sourceType="python",
                                         annotation='Stop the slider moving forward on the timeline.',
                                         command='python("from time_scrubber import core as t_scrub;t_scrub.forward_timeline_timer_on_release();")')
# Hotkey Creation command
cmds.hotkey(keyShortcut='Right', 
            name="{}NameCommand".format("TimeScrubForwardPress"), 
            releaseName="{}NameCommand".format("TimeScrubForwardRelease"),
            ctl=True,
            sht=True)

# # Time Scrub Backward
# When hotkey is pressed
cmds.nameCommand("{}NameCommand".format("TimeScrubBackwardPress"),
                 sourceType="python",
                 annotation='Move slider backward on the timeline while holding hotkey.',
                 command='python("from time_scrubber import core as t_scrub;t_scrub.backward_timeline_timer_on_press();")')
# When hotkey is released
cmds.nameCommand("{}NameCommand".format("TimeScrubBackwardRelease"),
                 sourceType="python",
                 annotation='Stop the slider moving backward on the timeline.',
                 command='python("from time_scrubber import core as t_scrub;t_scrub.backward_timeline_timer_on_release();")')
# Hotkey Creation command
cmds.hotkey(keyShortcut='Left', 
            name="{}NameCommand".format("TimeScrubBackwardPress"), 
            releaseName="{}NameCommand".format("TimeScrubBackwardRelease"),
            ctl=True,
            sht=True)
```


## Changing Hotkeys

To change the hotkey's for any of the commands, you can modify the code of the "cmds.hotkey" command. 
To change the key, replace keyShortcut="keyboardbutton" with any key on the keyboard.
If you want to include ctrl, alt or shift, maya has settings within cmds.hotkey that must be added in.
```python
# Example of Editing Custom Hotkeys
# Same part as before
cmds.nameCommand("{}NameCommand".format("TimeScrubBackwardPress"),
                 sourceType="python",
                 annotation='Move slider backward on the timeline while holding hotkey.',
                 command='python("from time_scrubber import core as t_scrub;t_scrub.backward_timeline_timer_on_press();")')
cmds.nameCommand("{}NameCommand".format("TimeScrubBackwardRelease"),
                 sourceType="python",
                 annotation='Stop the slider moving backward on the timeline.',
                 command='python("from time_scrubber import core as t_scrub;t_scrub.backward_timeline_timer_on_release();")')
# Changes
cmds.hotkey(keyShortcut='[', # '[' key is the new primary hotkey button instead of 'Left' (left-arrow button)
            name="{}NameCommand".format("TimeScrubBackwardPress"), 
            releaseName="{}NameCommand".format("TimeScrubBackwardRelease"),
            ctl=True,   # Ctrl-key is still turned on
            sht=False,  # Shift-key is turned off
            alt=False)  # Alt-key is turned off
            # So now, instead of "Ctrl" + "Shift" + "Left" arrow buttons for the time-scrubber backwards, it is now "Ctrl" + "["
```