# Writable register [4x]

> Source: https://seer-group.feishu.cn/wiki/IxFAwczAzi8XWskODHjcaWzpn9o (accessed 2026-07-10)
> Robokit API Protocol > ModbusTcp API

## Holding registers

The address bits in the protocol all start with 00001, so it is usually necessary to subtract 1 from the address in the ModbusTCP request instruction.

| Function | Data Type | Address Bit | Unit | Remarks |
| --- | --- | --- | --- | --- |
| Let the robot navigate to the target station along a path | uint16 | 00001 | —— | The id of the target site, greater than 0, after receiving it, the robot will change the address to 0 |
| Open-loop issue robot VX velocity (robot coordinate system) | float32 | 00005,00006 | m/s | Maximum value 3.0, if this value is exceeded, the robot will not respond. The duration of open-loop speed motion uses the value of ControlMotionDuration in the parameter configuration |
| Open-loop issue of robot VY velocity (robot coordinate system) | float32 | 00007,00008 | m/s | Maximum value 3.0, if this value is exceeded, the robot will not respond. The duration of open-loop speed motion uses the value of ControlMotionDuration in the parameter configuration |
| Open-loop issue of robot W (angular) velocity (robot coordinate system) | float32 | 00009,00010 | rad/s | Maximum value 2π, if this value is exceeded, the robot will not respond. The duration of open-loop speed motion uses the value of ControlMotionDuration in the parameter configuration |
| Open-loop issue of robot steering angle (robot coordinate system) | float32 | 00011,00012 | rad | Only meaningful for (Steering Wheel Robot) |
| Set Fork Height | float32 | 00013,00014 | m | After receiving, the robot will change this value to -1, which is only meaningful for robots with forks |
| Linear motion (translation) in the X direction | float32 | 00015,00016 | m | Move [4x]00022 the distance set by this register at the speed set by the robot X direction, and the robot will change this value to 0 after receiving it |
| Linear motion (translation) in the Y direction | float32 | 00017,00018 | m | Move along the robot's [4x]00024 set speed in the Y direction for the distance set by this register (only supported by omnidirectional robots), and the robot will change this value to 0 |
| Rotate | float32 | 00019,00020 | rad | Rotate the angle set by this register at the angular velocity set by [4x]00026, and the robot will change this value to 0 |
| Linear motion velocity in the X direction (translational motion) | float32 | 00022,00023 | m/s | Set the speed of the robot's linear motion along the X direction (positive for forward, negative for backward), with a default value of 0.2 m/s |
| Linear motion velocity in the Y direction (translational motion) | float32 | 00024,00025 | m/s | Set the speed of the robot's linear motion along the Y direction (positive for leftward movement, negative for rightward movement), with a default value of 0.2 m/s |
| Rotational angular velocity | float32 | 00026,00027 | rad/s | Set the angular velocity of the robot's rotation (positive for counterclockwise rotation, negative for clockwise rotation), with a default value of π/9 rad/s |
| Translation and rotation modes | uint16 | 00028 | —— | 0 = Mileage Mode (exercise based on mileage),<br>1 = Positioning mode, default is mileage mode |
| Switch Map | uint16 | 00029 | —— | The map number (i.e., the map file name, starting from 1) will be changed to 0 by the robot after receiving it. |
| Play Audio | uint16 | 00030 | —— | The number of the audio (i.e., the audio file name, starting from 1) will be changed to 0 by the robot after receiving it. |
| Execute the pre-stored task chain | uint16 | 00031 | —— | The number of the pre-stored task chain (i.e., the task chain name, starting from 1) will be changed to 0 by the robot after receiving it. |
| Set Shelf Description File | uint16 | 00032 | —— | The number of the shelf description file (i.e., the name of the shelf description file, starting from 1) will be changed to 0 by the robot after receiving it. |
| Clear Shelf Description File | uint16 | 00033 | —— | Write 1 and then clear the shelf description file. After receiving this, the robot will change the address to 0 |
| The jacking mechanism rises | uint16 | 00050 | —— | After writing 1, the jacking starts to rise, and the robot will change the address to 0 |
| Jacking mechanism descends | uint16 | 00051 | —— | After writing 1, the jacking starts to descend, and the robot will change the address to 0 |
| Jacking mechanism stopped | uint16 | 00052 | —— | After writing 1, the jacking stops, and the robot will change the address to 0 |
| Height setting of the jacking mechanism | uint16 | 00053 | 0.001m | After writing the value, the jacking mechanism starts to operate to the specified height. After receiving the signal, the robot will change this address to 0, which is only meaningful for jacking mechanisms that support fixed-height operation |
| Tractor Feeding | uint16 | 00054 | —— | After writing 1, the traction starts feeding, and the robot will change this address to 0 |
| Tractive Feeding | uint16 | 00055 | —— | After writing 1, the traction starts to feed, and the robot will change the address to 0 |
| SRC Control Mode | uint16 | 00056 | —— | Write 1 for SRC control, and the robot will change the address to 0 after receiving it. |
| SRC Listening Mode | uint16 | 00057 | —— | Write 1 for SRC monitoring, and the robot will change the address to 0 after receiving it. |
| DI is set to available | uint16 | 00061 | —— | Write the id corresponding to the DI, set this DI as available, and after receiving it, the robot will change this address to 65535 |
| DI is set to disabled | uint16 | 00062 | —— | Write the id corresponding to the DI, set this DI to disabled, and the robot will change this address to 65535 |
| Virtual DI is set to high level | uint16 | 00063 | —— | Write to set the number of virtual DI (for versions before SRC-2000 (S) 1.2.10, the 0th virtual DI is DI with actual id 9; for versions after SRC-2000 (S) 1.2.10, the 0th virtual DI is DI with actual id of 11), set the virtual DI to high, and the robot will change the address to 65535 after receiving it |
| Virtual DI is set to low level | uint16 | 00064 | —— | Write to specify which virtual DI to set (for versions prior to SRC-2000(S) 1.2.10, the 0th virtual DI is the DI with actual id 9; for versions after SRC-2000(S) 1.2.10, the 0th virtual DI is the DI with actual id 11), set this Virtual DI to low level, and the robot will change this address to 65535 |
| Motor Zeroing | uint16 | 00065 | —— | Write the motor name (note that the motor name needs to be pre-configured as a number in the robot model, with a range of [0, 65535)), and after receiving it, the robot will change this address to 65535 |
| Set Fork Forward and Backward (Deprecated) | float32 | 00071,00072 | m | ① In the case of no draw wire encoder,<br>2 = Forward movement,<br>1 = Move backward,<br>0 = Stop<br>② For the case with a draw wire encoder, the input value is the forward movement distance of the shelf (positive for forward, negative for backward)<br>After receiving it, the robot will change this address to 65535<br>3.3.1.1+ Changed to use scripting method |
| spin_direction | int16 | 00080 | rad | 0 = nearby<br>1 = Counterclockwise<br>-1 = Clockwise<br>Note: If the robot receives a value other than (0, -1, 1), it will change the address bit to 0 |
| increase_spin_angle | float32 | 00081,00082 | rad | Add an angle to the current tray angle. If the angle is positive, it rotates counterclockwise; if negative, it rotates clockwise. After receiving this, the robot will change this address to 0 |
| robot_spin_angle | float32 | 00083,00084 | rad | Turn the angle of the tray to an angle in the robot coordinate system.<br>spin_direction is 0, then turn around nearby;<br>spin_direction is 1, then turn counterclockwise;<br>spin_direction is -1, turn clockwise<br>The robot will change the address to 0. |
| global_spin_angle | float32 | 00085,00086 | rad | Rotate the angle of the tray to an angle in the world coordinate system. spin_direction is 0, then rotate to the nearest position; spin_direction is 1, then rotate counterclockwise; spin_direction is -1, then rotate clockwise. 0 will be assigned to this address after the robot receives it. |
| Clear all error messages | uint16 | 00090 | —— | Write 1, then clear all error messages. After receiving this, the robot will change the address to 0 |
| Setting error (Not yet enabled) | uint16 | 00094 | —— | The value written is the alarm code number, and the robot will automatically set the level based on the range of the alarm code |
| Clear specified error (not yet enabled) | uint16 | 00095 | —— | The value written is the alarm code number to be cleared |
| Call Script | uint16 | 00200 | —— | The type of action in the script (temporarily undefined), after receiving which the robot will change the address to 0 and call modbusFunction.py, which will read the action type, parse the parameters from 00201 to 00230, and execute the action |
| Parameters for calling the script | uint16(array) | 00201-00230 | —— | The parameters of the script called by 00200, whose meanings are defined according to the modbusFunction.py script (not used for other functions) |
| ... | ... | ... | ... | ... |

> Warning: [4x] 00100-00109 are registers for internal use by the robot, do not read or write to them

> Note: [4x] 00110-00127 is available for users to freely use

> Note: Since the NetProtocol TCP API can also issue manual control speeds, we agree that the robot will prioritize responding to the speed issued via the NetProtocol TCP API. For example, if the X-direction speed of the robot is set to 0.1 m/s through ModbusTCP [4x] 00005, the robot will move forward at 0.1 m/s. At this time, if vx = 0.2 m/s is issued via the NetProtocol TCP API, the robot will move forward at 0.2 m/s. If ModbusTCP is needed to set the speed again, a speed other than 0.1 m/s (such as 0.11 m/s) needs to be set, and only then will the robot move forward at 0.11 m/s.
