import sys
if sys.prefix == 'C:\\dev\\ros2_humble_ws\\.pixi\\envs\\default':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = 'C:\\dev\\ros2_humble_ws\\install\\my_talker_listener'
