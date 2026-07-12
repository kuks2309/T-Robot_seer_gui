# Path Navigation

> Source: https://seer-group.feishu.cn/wiki/OLxIw8U5CiGrdak3SVHc23KXndd (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Navigation API

Path navigation is for a given target station, with the robot automatically planning the path for operation, during which it will pass through other intermediate stations but will not stop.

> Note:
> 1. This interface is only used in single-vehicle scenarios such as task chains and verification tests. It cannot be used in scheduling scenarios. In scheduling scenarios, dangerous situations such as discontinuous speed and failure to follow the path may occur.
> 2. If the current task is not completed, after issuing a new navigation task using this API, the current task will be cancelled, and the newly issued task will be executed immediately.
> 3. This API does not enforce the `task_id` field.
> 4. task_id cannot be repeated.
> 5. If you want to implement the function of appending navigation tasks, you can use the API for navigating to a specified path.
> 6. After this API issues a valid task, the robot will automatically clear the following error codes:
>    - Warning Level: 54901, 54231, 54027, 54208, 54028, 54070, 55300, 54313
>    - Error Level: 53000, 52114, 52115, 52200, 52201, 52202, 52203, 52204, 52300, 52400, 52600, 52700, 52701, 52702, 52703, 52704, 52705, 52706, 52708, 52710, 52713, 52714, 52715, 52800, 52803, 52950, 52951, 52952, 52309, 52801, 52161, 52162, 52168, 52179, 52961, 52164, 52165, 52166, 52167, 52963, 52716, 52717, 52803, 52804, 52805, 52032, 52044, 52313

## Request

- **Number**: 3051 (0x0BEB)
- **Name**: robot_task_gotarget_req
- **Description**: Path Navigation
- **JSON Data Area**: See the table below

> Precautions: Usually, this API needs to be used in conjunction with Query the navigation status of the robot to query the current arrival status of the robot

### 1. Pure fixed path navigation

```json
// Example 1.1 The robot travels along the LM2->LM1 route to LM1.
{
  "source_id": "LM2",
  "id": "LM1"
}
```

Advanced path navigation supports user-defined optional attributes. For example, it supports configuring parameters such as maximum speed, maximum acceleration, and arrival angle. A complete fixed path navigation instruction is shown in Example 1.2.

```json
// Example 1.2 Complete Path Navigation Instructions
{
  "source_id": "LM2",
  "id": "LM1",
  "angle": 1.57,
  "method": "backward",
  "max_speed": 0.2,
  "max_wspeed": 0.2,
  "max_acc": 0.1,
  "max_wacc": 0.1,
  "duration": 100,
  "orientation": 90,
  "spin": true
}
```

Table 1.1 Meaning of Pure Path Navigation Instructions

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| id | string | Target Site Name<br>When the robot executes an operation in place, its fixed value is "SELF_POSITION" | No |
| source_id | string | Starting Station Name<br>When the starting position is not at a station but the current position of the robot, its value is fixed as "SELF_POSITION" | No |
| task_id | string | Task Number | Yes |
| angle | number | Angle value of the target site (world coordinate system), unit: rad | Yes |
| method | string | The movement mode can only be "forward" (walking forward) or "backward" (walking backward), and if omitted, the mode configured on the path will be used | Yes |
| max_speed | number | Maximum speed, unit m/s | Yes |
| max_wspeed | number | Maximum angular velocity, unit rad/s | Yes |
| max_acc | number | Maximum acceleration, unit m/s^2 | Yes |
| max_wacc | number | Maximum angular acceleration, unit rad/s^2 | Yes |
| duration | number | Waiting time of the robot after navigation ends, unit: ms | Yes |
| orientation | number | Angle maintained by the omnidirectional vehicle (not currently in use) | Yes |
| spin | boolean | Follow-up or not | Yes |
| delay | number | Delays the time to end the navigation state, with the unit in ms, defaulting to 0 | Yes |
| start_rot_dir (>=3.4.6.1802) | number | Starting in-place rotation direction<br>-1: Clockwise rotation<br>0: Rotate towards the nearest direction<br>1: Counterclockwise rotation | Yes |
| end_rot_dir (>=3.4.6.1802) | number | Rotation direction at the point<br>-1: Clockwise rotation<br>0: Rotate towards the nearest direction<br>1: Counterclockwise rotation | Yes |
| reach_dist | number | Position Accuracy (m) | |
| reach_angle | number | Angle accuracy to point, unit: rad | |
| skill_name | string | "Action" indicates performing an action at the current point, or "GotoSpecifiedPose" represents path navigation | Yes |

### 2. Secondary positioning adjustment of fixed path navigation PGV

After reaching the end point, the robot supports secondary position adjustment based on the QR codes on the ground or on the shelves.

```json
// Example 2.1 The robot moves from LM2 to AP1, using the top-view PGV for secondary position adjustment.
{
  "id": "AP1",
  "source_id": "LM2",
  "task_id": "123456",
  "use_pgv": true,              //Using upward-view PGV for adjustment
  "pgv_adjust_dist": 0.3,       //Maximum adjustment radius
  "pgv_adjust_cx": -0.3,        //Center offset of the adjustment range
  "pgv_adjust_cy": 0
}
```

Table 2.1 Meaning of Secondary Adjustment Instructions for Path Navigation Based on QR Codes

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| use_pgv | bool | Whether to use the top-view PGV to recognize the QR code for secondary adjustment of the point position | Yes, default is false |
| pgv_adjust_dist | number | The maximum radius of the range for secondary adjustment (used for adjustment methods 3 and 4) | Yes |
| pgv_adjust_cx | number | The position of the center x of the secondary adjustment range in the QR code coordinate system (this coordinate system is parallel to the current robot coordinate system), (used for the 4th adjustment method) | Yes |
| pgv_ajdust_cy | number | The position of the center y of the secondary adjustment range in the QR code coordinate system (this coordinate system is parallel to the current robot coordinate system), (used for the 4th adjustment method) | Yes |
| pgv_x_adjust | number | In PGV adjustment mode, only the error in the x-direction of the cart is adjusted (used for the second adjustment method). | Yes |
| use_down_pgv | bool | Whether to use the downward-looking PGV to recognize the QR code for secondary adjustment of the position | Yes |

### 3. Fixed path navigation with operation

The robot supports the control of lifting devices, fork devices, pallet devices, and towing devices

#### 3.1 Jacking Equipment

The robot can lift or lower the goods by means of recognition.

```json
// Example 3.1.1 The robot arrives at AP1 by identifying the shelf, then performs secondary positioning via the QR code on the shelf, and finally lifts the goods.
{
  "id": "AP1",
  "source_id": "LM2",
  "task_id": "12344321",
  "operation": "JackLoad",
  "jack_height": 0.04,
  "recognize": true,
  "use_pgv": true
}
```

```json
// Example 3.1.2 The robot arrives at AP1, then performs secondary position adjustment using the downward-facing PGV, and finally lowers the goods.
{
  "id": "AP1",
  "source_id": "LM2",
  "task_id": "12344321",
  "operation": "JackUnload",
  "use_down_pgv": true
}
```

```json
// Example 3.1.3 The robot arrives at AP1 and raises the lifting device to a height of 0.2m.
{
  "id": "AP1",
  "source_id": "LM2",
  "task_id": "12344321",
  "operation": "JackHeight",
  "jack_height": 0.2
}
```

Table 3.1. Path Navigation with Jacking Equipment

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| operation | string | Controls the actions of the lifting device. Supported actions:<br>- JackLoad: Lift to load cargo, setting the robot to the carrying state.<br>- JackUnload: Lower to unload cargo, clearing the robot's carrying state.<br>- JackHeight: Lift to maximum height.<br>- Wait: No action. | Yes, default is Wait |
| jack_height | number | The height of the jacking operation. When JackLoad and JackUnload are performed, this value is used as the target height for jacking. | Yes |

#### 3.2 Forklift Equipment

Robots (forklifts or pallet jacks) can lift or lower pallets through recognition.

```json
// Example 3.2.1 The robot moves the forks to the start_height, then identifies the pallet to determine the target point position. Next, the robot moves to the target point, lifts the shelf, and loads the goods.
{
  "id": "AP1",
  "source_id": "LM2",
  "task_id": "12344321",
  "operation": "ForkLoad",
  "start_height": 0.1,
  "end_height": 1.0,
  "recognize": true
}
```

```json
// Example 3.2.2 The robot moves the forks to the start_height, then proceeds to the target point. After arriving, the robot lowers the forks and unloads the goods.
{
  "id": "AP1",
  "source_id": "LM2",
  "task_id": "12344321",
  "operation": "ForkUnload",
  "start_height": 0.5,
  "end_height": 0.1
}
```

```json
// Example 3.2.3 The robot raises the forks to a height of 0.5m while traveling to point AP1.
{
  "id": "AP1",
  "source_id": "LM2",
  "task_id": "12344321",
  "operation": "ForkHeight",
  "fork_mid_height": 0.5
}
```

```json
// Example 3.2.4 After arriving at AP1, the robot raises the forks to a height of 0.1m.
{
  "id": "AP1",
  "source_id": "LM2",
  "task_id": "12344321",
  "operation": "ForkHeight",
  "end_height": 0.1
}
```

```json
//Example 3.2.5 After arriving at AP1, the robot moves the forks forward by 0.1m.
{
  "id": "AP1",
  "source_id": "LM2",
  "task_id": "12344321",
  "operation": "ForkForward",
  "fork_dist": 0.1
}
```

```json
// Example 3.2.6 The robot moves the forks to the start_height, then identifies the pallet (shelf/s0002.shelf) to determine the target point position.
{
  "id": "AP1",
  "source_id": "LM2",
  "task_id": "12344321",
  "operation": "ForkLoad",
  "start_height": 0.1,
  "end_height": 1.0,
  "recognize": true,
  "recfile":"shelf/s0002.shelf"
}
```

Table 3.2 Path Navigation with Forklift Equipment

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| operation | string | Controls the actions of the forklift device. Supported actions:<br>- ForkLoad: Load cargo with the fork, setting the forklift to the carrying state.<br>- ForkUnload: Unload cargo with the fork, setting the forklift to the non-carrying state.<br>- ForkHeight: Lift the fork to maximum height.<br>- ForkForward: Move the fork forward.<br>- Wait: No action. | Yes, default is Wait |
| start_height | number | Lifting height before the fork starts | Yes |
| fork_mid_height | number | Lifting height during the fork travel | Yes |
| end_height | number | Lifting height after the fork reaches the point | Yes |
| fork_dist | number | Reach-type fork, reach distance | Yes |

#### 3.3 Roller Equipment

The robot supports the control of single-roller equipment

```json
// Example 3.3.1 The robot loads goods on the left side using rollers.
{
  "id": "AP1",
  "source_id": "LM2",
  "task_id": "12345",
  "operation": "RollerLoad",
  "direction ": "left"
}
```

```json
// Example 3.3.2 The robot unloads goods on the right side using rollers.
{
  "id": "AP1",
  "source_id": "LM2",
  "task_id": "12345",
  "operation": "RollerUnload",
  "direction": "right"
}
```

Table 3.3. Path Navigation with Roller Equipment

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| operation | string | Controls the actions of the roller equipment, supported actions:<br>RollerLoad (roller loading goods)<br>RollerUnload (Roller unload goods)<br>RollerRoll (Roller rotation, corresponding direction only left and right)<br>RollerPreLoad (Roller preload goods)<br>RollerStop (Roller stop)<br>RollerPass (Pass left/right. Both baffles are lowered, the roller stops rotating after passing, and the baffles do not rise, corresponding direction only left and right)<br>RollerInverse (Set the roller rotation direction to be reversed)<br>RollerInverseReset (Set the roller to the default rotation direction)<br>Wait (do nothing) | Yes, default is Wait |
| direction | string | left (Left),<br>right (Right),<br>front (Front),<br>back (Back) | Yes |

#### 3.4 Traction Equipment

Robot supports traction equipment

```json
// Example 3.4.1 The robot identifies and tows the goods.
{
  "id": "AP1",
  "operation": "HookLoad",
  "source_id": "LM2",
  "task_id": "12345",
  "recognize": true
}
```

```json
// Example 3.4.2 The robot releases the towed goods.
{
  "id": "AP1",
  "operation": "HookUnload",
  "source_id": "LM2",
  "task_id": "12345"
}
```

Table 3.4. Path Navigation with Towing Equipment

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| operation | string | Controls the actions of the traction equipment, supported actions:<br>HookLoad (traction of goods)<br>HookUnload (unloading of goods)<br>Wait (no action) | Yes, default is Wait |

#### 3.5 Audio Devices

```json
// Example 3.5.1 After arriving at point AP1, the robot plays the "navigation" music on a loop.
{
  "id": "AP1",
  "operation": "sound",
  "source_id": "LM2",
  "task_id": "12345",
  "sounds_args": {
    "name": "navigation",
    "loop": 1
  }
}
```

```json
// Example 3.5.2 The robot stops the music after arriving at point AP1.
{
  "id": "AP1",
  "operation": "sound",
  "source_id": "LM2",
  "task_id": "12345",
  "sounds_args": {
    "stop": 1
  }
}
```

```json
{
  "id": "SELF_POSITION",
  "operation": "sound",
  "sounds_args": {
    "name": "navigation",
    "loop": 1
  }
}
```

Table 3.5 Explanation of sound_args Parameter

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| name | string | Audio Name | Yes, default is empty |
| loop | int | 0: Play once only<br>1: Loop playback | Yes, default 0 |
| stop | int | 0: Indicates no processing<br>1: Indicates closing | Yes, default 0 |

#### 3.6 Wait for DI trigger

Example 3.5.1, after the robot reaches point AP1, it waits in place for DI1 to become true and DI2 to become false, or waits for 10 seconds before the task is completed.

```json
// Note: RBK versions 3.3.5.58 to 3.3.5.62 are not compatible with this format!
{
  "id": "AP1",
  "operation": "WaitDI",
  "source_id": "LM2",
  "task_id": "12345",
  "args": {
    "DI": [
            {
                "id": 1,
                "status": true
            },
            {
                "id": 2,
                "status": false
            }
      ],
      "timeout": 10
  }
}
```

or

```json
{
  "id": "AP1",
  "operation": "WaitDI",
  "source_id": "LM2",
  "task_id": "12345",
  "1": true,
  "2": false,
  "args": {"timeout": 10}
}
```

Table 3.5 Explanation of WaitDI Parameter

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| DI | object | The json object of DI contains id and status | No |
| timeout | double | Timeout for task completion (s) | Yes |

#### 3.7 Control DO Switch

Example 3.7.1 shows that after the robot reaches AP1, it executes the control DO state, with the input parameters indicating that the robot turns on DO1 and turns off DO2

```json
{
  "id": "AP1",
  "operation": "SetDO",
  "source_id": "LM2",
  "task_id": "12345",
  "args": {
    "DO": [
      {
        "id": 1,
        "status": true
      },
      {
        "id": 2,
        "status": false
      }
    ]
  }
}
```

Alternatively, although this method is not recommended

```json
{
  "id": "AP1",
  "operation": "SetDO",
  "source_id": "LM2",
  "task_id": "12345",
  "1": true,
  "2": false
}
```

Table 3.7.1 Description of SetDO Parameters

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| DO | object | The json object of DO contains id and status | No |

#### 3.8 Wait for the Triggle to trigger the script action

```json
// Example 3.9.1 demonstrates that after the robot arrives at AP1, it waits for a trigger to execute the corresponding script action. If the execution is completed, the task is considered finished.
{
  "id": "AP1",
  "script_name": "syspy/triggleScript.py",
  "script_args": {},
  "operation":"Script",
  "source_id": "LM2",
  "task_id": "12345"
}
```

#### 3.9 Single Motor Control

// TODO

#### 3.10 Adjust on the QR code

Control the robot to perform position adjustment on the QR code

```json
// Example 3.10.1 demonstrates adjusting the position at the current point using a top-view PGV.
{
  "id": "SELF_POSITION",
  "operation": "GoPGV",
  "source_id": "SELF_POSITION",
  "task_id": "123",
  "use_pgv": true,
  "use_down_pgv": false
}
```

```json
// Example 3.10.2 demonstrates adjusting the position at the current point using a downward-facing PGV.
{
  "id": "SELF_POSITION",
  "operation": "GoPGV",
  "source_id": "SELF_POSITION",
  "task_id": "1234",
  "use_pgv": false,
  "use_down_pgv": true
}
```

Table 3.10.1 Explanation of Adjusting PGV Parameters

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| use_pgv | bool | Whether to perform top-view PGV adjustment | No |
| use_down_pgv | bool | Whether to perform downward-looking PGV adjustment | No |

> Note that if both use_pgv and use_down_pgv are true, adjustment will be made according to the top-view pgv

### 4. Perform the operation in place

The robot's `operation` can be executed not only during the early, middle, and late stages of navigation but also in place. Executing in place requires setting `id` to `SELF_POSITION`, `source_id` to `SELF_POSITION`

```json
// Example 4.1 demonstrates executing the JackLoad operation at the current point.
{
  "id": "SELF_POSITION",
  "source_id": "SELF_POSITION",
  "task_id": "12345678abcdefgh",
  "operation": "JackLoad"
}
```

### 5. Execute script with a fixed path

Table 5.0.0 Fixed Path Execution Script, Explanation of Script-Related Fields

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| operation | string | Always write "Script" | No |
| script_name | string | Script name. Actually the relative path of the script, for example:<br>"syspy/goPath.py" | No |
| script_args | object | Parameters actually defined in the script. For example:<br>`{"x": 1.0, "y": 0.0, "coordinate":"robot"}` | Based on the actual situation of the script |

#### 5.1 Generic Script

Robots can execute scripts before navigation, during navigation, or after navigation is completed.

```json
// Example 5.1.1 demonstrates that after the robot goes to point LM1, it executes the script firstScript.py with the input parameters being {"hello":"world"}.
{
  "script_name": "firstScript.py",
  "script_args": {
    "hello": "world"
  },
  "operation": "Script",
  "id": "LM1",
  "source_id": "LM2",
  "task_id": "12344321",
  "script_stage": 2
}
```

```json
//Example 5.1.2 demonstrates that while the robot is on its way to LM1, it executes the script firstScript.py with the input parameters being {"hello":"world"}.
{
  "script_name": "firstScript.py",
  "script_args": {
    "hello": "world"
  },
  "operation": "Script",
  "id": "LM1",
  "source_id": "LM2",
  "task_id": "12344321",
  "script_stage": 1
}
```

```json
// Example 5.1.3 demonstrates that before the robot goes to LM1, it executes the script firstScript.py with the input parameters being {"hello":"world"}.
{
  "script_name": "firstScript.py",
  "script_args": {
    "hello": "world"
  },
  "operation": "Script",
  "id": "LM1",
  "source_id": "LM2",
  "task_id": "12344321",
  "script_stage": 0
}
```

Table 5.1.1 General Script Description

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| operation | string | "script" | No |
| script_name | string | Script file name (actually the relative path of the script) | No |
| script_args | object | The input parameter of the script, which is a JSON string | Yes |
| script_stage | int | 0: Script executed before navigation<br>1: Script executed during navigation<br>2: Script executed after navigation is completed<br>3: Script Control Navigation | Yes, default is 2 |

#### 5.2 Built-in script goPath.py, navigate by custom path

goPath.py is used to send a path in world coordinates or robot coordinate system to the robot.

```json
// Example 5.2.1 demonstrates the robot executing the script goPath.py at its current position, with the input parameters indicating that the robot moves forward 1 meter in its own coordinate system.
{
  "script_name": "syspy/goPath.py",
  "script_args": {
    "x": 1.0,
    "y": 0.0,
    "coordinate": "robot"
  },
  "operation": "Script",
  "id": "SELF_POSITION",
  "source_id": "SELF_POSITION",
  "task_id": "12344321"
}
```

```json
// Example 5.2.2 demonstrates the robot executing the script goPath.py at its current position, with the input parameters indicating that the robot moves to the world coordinate position x: 1.0, y: 0.0.
{
  "script_name": "syspy/goPath.py",
  "script_args": {
    "x": 1.0,
    "y": 0.0,
    "coordinate": "world"
  },
  "operation": "Script",
  "id": "SELF_POSITION",
  "source_id": "SELF_POSITION",
  "task_id": "12344321"
}
```

Table 5.2.1 Description of Input Parameters for goPath.py

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| x | double | x coordinate, m | No |
| y | double | y coordinate, | No |
| coordinate | string | "robot" Robot Coordinate System<br>"world" World Coordinate System | No |
| theta | double | Robot angle, the coordinate system corresponds to the checked content of "coordinate", rad | Yes |
| reachAngle | double | Point angle accuracy, rad | Yes |
| reachDist | double | Point position accuracy, m | Yes |
| backMode | int | 1: Walking backward<br>0: Walking forward | Yes, default 0 |
| useOdo | int | 1: Use mileage-based movement<br>0: Use point-based movement | Yes, default 0 |
| hold_dir | double | Translation angle of omnidirectional vehicle model, ° | Yes, default is 999 (not enabled) |

#### 5.3 Built-in script setDO.py, which controls multiple DO switches simultaneously

The setDO.py script is used to control the on/off states of multiple DOs simultaneously.

```json
// Example 5.3.1 demonstrates the robot executing the script setDO.py at its current position, with the input parameters indicating that the robot turns on DO1 and turns off DO2.
{
  "script_name": "syspy/setDO.py",
  "script_args": {
    "DO": [
      {
        "id": 1,
        "status": true
      },
      {
        "id": 2,
        "status": false
      }
    ]
  },
  "operation": "Script",
  "id": "SELF_POSITION",
  "source_id": "SELF_POSITION",
  "task_id": "12344321"
}
```

Table 5.3.1 Description of Input Parameters for setDO.py

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| DO | object | The json object of DO contains id and status | No |

#### 5.4 Built-in script waitDI.py

The waitDI.py script is used to make the vehicle wait until certain DIs reach a certain state, or until the timeout condition is met, at which point the task is considered completed.

```json
// Example 5.4.1 demonstrates the robot executing the script waitDI.py at its current position. The input parameters indicate that the robot plays the "wind" audio, then waits in place for DI1 to become true and DI2 to become false, or waits for 10 seconds before the task is completed and the audio stops.
{
  "script_name": "syspy/waitDI.py",
  "script_args": {
    "DI": [
      {
        "id": 1,
        "status": true
      },
      {
        "id": 2,
        "status": false
      }
    ],
    "timeout": 10,
    "soundName": "wind"
  },
  "operation": "Script",
  "id": "SELF_POSITION",
  "source_id": "SELF_POSITION",
  "task_id": "12344321"
}
```

Table 5.4.1 Description of Input Parameters for waitDI.py

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| DI | object | The json object of DI contains id and status | No |
| timeout | double | Timeout for task completion (s) | Yes |
| soundName | string | Audio name while waiting for DI | Yes |

#### 5.5 Built-in script sound.py, controlling audio devices

The sound.py script is used to control the playback and stop of audio.

```json
// Example 5.5.1 demonstrates the robot executing the script sound.py at its current position, with the input parameters indicating that the robot starts playing the "navigation" audio on a loop.
{
  "script_name": "syspy/sound.py",
  "script_args": {
    "name": "navigation",
    "loop": 1
  },
  "operation": "Script",
  "id": "SELF_POSITION",
  "source_id": "SELF_POSITION",
  "task_id": "12344321"
}
```

```json
// Example 5.5.2 demonstrates the robot executing the script sound.py at its current position, with the input parameters indicating that the robot stops playing audio.
{
  "script_name": "syspy/sound.py",
  "script_args": {
    "stop": 1
  },
  "operation": "Script",
  "id": "SELF_POSITION",
  "source_id": "SELF_POSITION",
  "task_id": "12344321"
}
```

Table 5.5.1 Description of Input Parameters for sound.py

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| name | string | Audio Name | Yes, default is empty |
| loop | int | 0: Play once only<br>1: Loop playback | Yes, default 0 |
| stop | int | 0: Indicates no processing<br>1: Indicates closing | Yes, default 0 |

#### 5.6 Switch the map at the current point and automatically reposition (used for map switching in elevators and automatic doors)

The switchMap.py script is used for map switching.

```json
// Example 5.6.1 demonstrates the robot executing the script switchMap.py at its current position, with the input parameters indicating that the robot switches to the "mizhan" map.
{
  "script_name": "syspy/switchMap.py",
  "script_args": {
    "map": "mizhan"
  },
  "operation": "Script",
  "id": "SELF_POSITION",
  "source_id": "SELF_POSITION",
  "task_id": "12344321"
}
```

Table 5.6.1 Description of Input Parameters for switchMap.py

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| map | string | Map Name | No |

### 6. Rotate in place

Control the robot to rotate 90° in place, with a maximum angular velocity of 90°/s. The angle of rotation is based on laser positioning, rather than odometry positioning.

```json
{
    "move_angle": 1.57,
    "skill_name": "GoByOdometer",
    "speed_w": 1.57,
    "loc_mode": 1
}
```

Table 6.2 Input Parameter Description

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| move_angle | double | Rotation Angle | No |
| speed_w | double | Angular velocity | No |
| skill_name | string | Task type, can only be GoByOdometer | No |
| loc_mode | uint | Positioning mode. 1 indicates laser positioning, 0 or others indicate positioning by mileage. | The default value is 0 |

### 7. Free Navigation (only supports the two-wheel differential drive chassis model)

```json
{
  "freeGo": {
    "theta": 2.7610862764774287,
    "x": -8.619220466436861,
    "y": 2.9715085548101388
  },
  "id": "SELF_POSITION"
}
```

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| freeGo | string | indicates the use of free navigation | No |
| x | double | Target point coordinates | No |
| y | double | Target point coordinates | No |
| theta | double | Target point coordinates | No |

Example:

> Note: An image on the original page could not be exported.

## Response

- **Number**: 13051 (0x32FB)
- **Name**: robot_task_gotarget_res
- **Description**: Response of path navigation
- **JSON Data Area**: See the table below

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| ret_code | number | API Error Code | Yes |
| create_on | string | API Upload Timestamp | Yes |
| err_msg | string | Error Message | Yes |

### Response Example

```json
{
  "ret_code": 0
}
```

```
5A 01 00 01 00 00 00 0E 32 FB 0B EB 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
