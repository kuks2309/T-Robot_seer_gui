# Coordinate System

> Source: https://seer-group.feishu.cn/wiki/IqEawUb3LiUehUkrZ4ccLaqAnUc (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Overview

In Robokit, there are two sets of coordinate system, namely the global coordinate system and the robot coordinate system. The global coordinate system is the right-handed coordinate system, that is, the coordinate system of the map and the operations related to the map and the location all use the global coordinate system. For example, the position of the robot (x, y, r) describes the x coordinate, y coordinate, and r angle of the robot in the global coordinate system. For the movement of the robot itself, you need to refer to the robot coordinate system. The robot coordinate system is the right-hand coordinate system.

## Global Coordinate System

The global coordinate system is the right-handed coordinate system.

### Origin of Global Coordinate System

Open a map in Roboshop to see the origin of the global coordinate system of the map. You can also change the position of the origin in the map arbitrarily through the coordinate transformation tool.

*(image)*

## Robot Coordinate System

The robot coordinate system is the right-handed coordinate system.

### Origin of Robot Coordinate System

For a robot moving in a differential manner, the origin of the robot coordinate system is the center point of the wheelbase of the two wheels, as shown in the following figure:

*(image)*

> Note:
> When we talk about the speed of the robot, in general, vx is the speed of the robot in the x-axis direction of the robot coordinate system, vy is the speed of the robot in the y-axis direction of the robot coordinate system, and w is the angular velocity of the robot in robot coordinate system.
