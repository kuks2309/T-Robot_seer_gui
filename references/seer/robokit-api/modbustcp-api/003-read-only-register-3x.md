# Read-only register [3x]

> Source: https://seer-group.feishu.cn/wiki/OdYxw5rnui0wfikxkFScarOqnkg (accessed 2026-07-10)
> Robokit API Protocol > ModbusTcp API

## Input registers

The address bits in the protocol all start with 00001, so it is usually necessary to subtract 1 from the address in the ModbusTCP request instruction.

| Function | Data Type | Address Bit | Unit | Remarks |
| --- | --- | --- | --- | --- |
| Robot X Coordinate | float32 | 00001,00002 | m | |
| Robot Y Coordinate | float32 | 00003,00004 | m | |
| Robot angular coordinates | float32 | 00005,00006 | rad | |
| Current navigation station of the robot | int16 | 00007 | —— | The id number of the site, 0 indicates no navigation site |
| Robot Positioning Status | uint16 | 00008 | —— | 0 = Positioning failed,<br>1 = Correct positioning,<br>2 = Relocating,<br>3 = Positioning completed;<br>After the robot is just started, the positioning status is 2. When the positioning status changes to 3, the address bit [0x]00003 can be used to confirm that the positioning is correct. After confirmation, the positioning status will change to 1 |
| Current navigation status of the robot | uint16 | 00009 | —— | 0 = None,<br>1 = Waiting to execute navigation,<br>2 = Navigation is in progress,<br>3 = Navigation Paused,<br>4 = Arrival,<br>5 = Failure,<br>6 = Cancel,<br>7 = Timeout |
| Current navigation type of the robot | uint16 | 00010 | —— | 0 = No navigation,<br>1 = Free navigation to any point,<br>2 = Free navigation to the site,<br>3 = Path navigation to the site,<br>7 = translational rotation,<br>100 = Other |
| Robot Position Confidence Level | float32 | 00011,00012 | —— | Range is 0 to 1 |
| Battery Level | uint16 | 00013 | —— | Range is 0 to 100 |
| Battery Temperature | float32 | 00015,00016 | ℃ | |
| Battery Voltage | float32 | 00017,00018 | V | |
| Battery Current | float32 | 00019,00020 | A | |
| Controller Temperature | float32 | 00021,00022 | ℃ | |
| Controller humidity | float32 | 00023,00024 | —— | Range is 0 to 100 |
| Controller Voltage | float32 | 00025,00026 | V | |
| Total Mileage | float32 | 00027,00028 | m | Total cumulative mileage of the robot |
| Cumulative operating time | float32 | 00029,00030 | h | |
| Fatal Error Code | uint16 | 00031 | —— | Only Fatal code,<br>0 indicates none Fatal, if there are multiple Fatal, the first one will be displayed |
| Error Error Code | uint16 | 00032 | —— | Only Error code,<br>0 indicates no Error. If there are multiple Error, the first one is displayed |
| Error Error Code Collection | uint16 | 00120,00121,00122,00123,00124,00125 | —— | Only Error code set, 0 indicates no Error, if there are multiple Error, then the first six are displayed |
| Warning Error Code | uint16 | 00033 | —— | Only Warning codes, 0 indicates no Warning. If there are multiple Warning, the first one is displayed |
| The current station where the robot is located | int16 | 00034 | —— | ID of the current station where the robot is located, this judgment is relatively strict, the robot must be very close to a certain station (<50cm, otherwise it is 0, i.e., not at any station) |
| The previous station where the robot was located | int16 | 00035 | —— | ID of the previous station of the robot (0 indicates no previous station) |
| The next station the robot will pass through | int16 | 00036 | —— | The next station to pass on the robot navigation path id (0 means there is no next station) |
| Major Version Number | uint16 | 00037 | —— | |
| Minor Version Number | uint16 | 00038 | —— | |
| Patch Version Number | uint16 | 00039 | —— | |
| Redistribute Version Number | uint16 | 00040 | —— | |
| Current Map Name | uint16 | 00041 | —— | 0 indicates that the current map name cannot be converted to uint16 |
| Robot Map Loading Status | uint16 | 00042 | —— | 0 = Map loading failed,<br>1 = Map loaded successfully,<br>2 = Loading map |
| Whether the robot's control right has been preempted externally | uint16 | 00043 | —— | 0 = Self-occupied or unoccupied<br>1 = Preempted by external source |
| Reasons for being blocked | uint16 | 00044 | —— | 0 = Ultrasonic (Ultrasound),<br>1 = Laser (laser),<br>2 = Fallingdown (Fall Prevention Sensor),<br>3 = Collision (Collision Sensor),<br>4 = Infrared (Infrared Sensor),<br>5 = Lock (Vehicle Lock Switch),<br>6 = Dynamic Obstacle,<br>7 = Virtual Laser Point,<br>8 = 3D camera,<br>9 = Distance Sensor,<br>10 = DI ultrasound. Only when whether it is blocked ([1x]00002) = 1, this register is meaningful |
| Ultrasound ID number of the occurrence of blocking | int16 | 00045 | —— | Only when the cause of being blocked ([3x]00044) = 0 and whether blocked ([1x]00002) = 1, this register is meaningful |
| ID number of the DI that has been blocked | int16 | 00046 | —— | This register is meaningful only when the reason for being blocked ([3x]00044) = 2, 3, 4 and whether it is blocked ([1x]00002) = 1 |
| X coordinate of the blocking position | float32 | 00047,00048 | m | |
| Y coordinate of the blocking position | float32 | 00049,00050 | m | |
| Robot VX Speed | float32 | 00051,00052 | m/s | |
| Robot VY Speed | float32 | 00053,00054 | m/s | |
| Robot angular velocity | float32 | 00055,00056 | rad/s | |
| Fork Height | float32 | 00057,00058 | m | |
| Robot Rudder Angle | float32 | 00059,00060 | rad | This value is only meaningful for steering wheel robots |
| Jacking mechanism status | uint16 | 00061 | —— | 0x00 = Rising,<br>0x01 = Ascend to position,<br>0x02 = Descending,<br>0x03 = Descend to position,<br>0x04 = Stop,<br>0xFF = Execution failed |
| Roller (Belt) Status | uint16 | 00062 | —— | 0x01 = Standby,<br>0x02 = In execution,<br>0x03 = Execution completed,<br>0xFF = Execution failed |
| Real-time height of the jacking mechanism | uint16 | 00064 | 0.001m | The current real-time height of the jacking mechanism is only meaningful for jacking mechanisms that support fixed height |
| Jacking mechanism error code | uint16 | 00065 | —— | Error code when an error occurs in the jacking mechanism |
| Roller (Belt) Error Code | uint16 | 00066 | —— | Error code when an error occurs in the roller (belt) |
| RFID id | int16 | 00069 | —— | Currently read RFID id, only one id is provided, and if not read, it is -1 |
| IP 1 | uint16 | 00070 | —— | IP address first part (such as 192 in 192.168.1.2) |
| IP 2 | uint16 | 00071 | —— | IP address second part (such as 168 in 192.168.1.2) |
| IP 3 | uint16 | 00072 | —— | IP address third part (such as 1 in 192.168.1.2) |
| IP 4 | uint16 | 00073 | —— | IP address fourth part (such as 2 in 192.168.1.2) |
| Number of DI (normal) | uint16 | 00079 | —— | Number of DI (normal) |
| Number of DO (normal) | uint16 | 00080 | —— | Number of DO (normal) |
| Total mileage today | float32 | 00081,00082 | m | Total mileage traveled by the robot today |
| Current SRC Mode | uint16 | 00083 | —— | 0 = Control,<br>1 = Listening |
| Reasons for Robot Deceleration | uint16 | 00084 | —— | 0 = Ultrasonic (Ultrasound),<br>1 = Laser (laser),<br>2 = Fallingdown (Fall Prevention Sensor),<br>3 = Collision (Collision Sensor),<br>4 = Infrared (Infrared Sensor),<br>5 = Lock (Vehicle Lock Switch),<br>6 = Dynamic Obstacle,<br>7 = Virtual Laser Point,<br>8 = 3D camera,<br>9 = Distance Sensor,<br>10 = DI ultrasound. This register is meaningful only when whether to decelerate ([1x]00001) = 1 |
| Tray Angle | float32 | 00089-00090 | rad | Current tray angle of the robot |
| Rudder Angle Information | float32 | 00091-00098 | rad | Steering angle of multi-steering wheel vehicle (for dual steering wheels, 00091-00092 = steering angle of front steering wheel,<br>00093-00094 = Rear rudder wheel angle) |
| Controller System Time (Year) | uint16 | 00126 | —— | Year, such as 2022 |
| Controller System Time (Month) | uint16 | 00127 | —— | Month, such as 12 |
| Controller System Time (Day) | uint16 | 00128 | —— | Day, such as 14 |
| Controller System Time (Hour) | uint16 | 00129 | —— | Hour, such as 15 |
| Controller System Time (Minute) | uint16 | 00130 | —— | Minute, such as 30 |
| Controller System Time (Second) | uint16 | 00131 | —— | Second, such as 13 |
| Battery Cycle Count | int32 | 00135-00136 | | |
| Today's cumulative operating time | float32 | 00139-00140 | min | |
| ... | ... | ... | ... | ... |
