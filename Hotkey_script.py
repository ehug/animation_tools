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

# # Time Scrub Forward
cmds.nameCommand("{}NameCommand".format("TimeScrubForwardPress"),
                                         sourceType="python",
                                         annotation='Move slider forward on the timeline while holding hotkey.',
                                         command='python("from time_scrubber import core as t_scrub;t_scrub.forward_timeline_timer_on_press();")')
cmds.nameCommand("{}NameCommand".format("TimeScrubForwardRelease"),
                                         sourceType="python",
                                         annotation='Stop the slider moving forward on the timeline.',
                                         command='python("from time_scrubber import core as t_scrub;t_scrub.forward_timeline_timer_on_release();")')
cmds.hotkey(keyShortcut='Right', 
            name="{}NameCommand".format("TimeScrubForwardPress"), 
            releaseName="{}NameCommand".format("TimeScrubForwardRelease"),
            ctl=True,
            sht=True)

# # Time Scrub Backward
cmds.nameCommand("{}NameCommand".format("TimeScrubBackwardPress"),
                 sourceType="python",
                 annotation='Move slider backward on the timeline while holding hotkey.',
                 command='python("from time_scrubber import core as t_scrub;t_scrub.backward_timeline_timer_on_press();")')
cmds.nameCommand("{}NameCommand".format("TimeScrubBackwardRelease"),
                 sourceType="python",
                 annotation='Stop the slider moving backward on the timeline.',
                 command='python("from time_scrubber import core as t_scrub;t_scrub.backward_timeline_timer_on_release();")')
cmds.hotkey(keyShortcut='Left', 
            name="{}NameCommand".format("TimeScrubBackwardPress"), 
            releaseName="{}NameCommand".format("TimeScrubBackwardRelease"),
            ctl=True,
            sht=True)

# # Selected Keyframe(s) Move Up
cmds.nameCommand("{}NameCommand".format("MoveKeyframesUpPress"),
                 sourceType="python",
                 annotation='Move selected keyframes up in value while hotkey is held.',
                 command='python("from keyframe_elevator import core as key_elv;key_elv.keyframe_up_on_press();")')
cmds.nameCommand("{}NameCommand".format("MoveKeyframesUpRelease"),
                 sourceType="python",
                 annotation='Stops the selected keyframes from moving up in value when hotkey is released.',
                 command='python("from keyframe_elevator import core as key_elv;key_elv.keyframe_up_on_release();")')
cmds.hotkey(keyShortcut='Up', 
            name="{}NameCommand".format("MoveKeyframesUpPress"), 
            releaseName="{}NameCommand".format("MoveKeyframesUpRelease"),
            ctl=True,
            sht=True)

# # Selected Keyframe(s) Move Down
cmds.nameCommand("{}NameCommand".format("MoveKeyframesDownPress"),
                 sourceType="python",
                 annotation='Move selected keyframes down in value while hotkey is held.',
                 command='python("from keyframe_elevator import core as key_elv;key_elv.keyframe_down_on_press();")')
cmds.nameCommand("{}NameCommand".format("MoveKeyframesDownRelease"),
                 sourceType="python",
                 annotation='Stops the selected keyframes from moving down in value when hotkey is released.',
                 command='python("from keyframe_elevator import core as key_elv;key_elv.keyframe_down_on_release();")')
cmds.hotkey(keyShortcut='Down', 
            name="{}NameCommand".format("MoveKeyframesDownPress"), 
            releaseName="{}NameCommand".format("MoveKeyframesDownRelease"),
            ctl=True,
            sht=True)