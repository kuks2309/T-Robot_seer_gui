# Query Batch Data 2

> Source: https://seer-group.feishu.cn/wiki/BDXiwiG1Gi8APckXK9CcKZJFnge (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Number**: 1101 (0x044D)
- **Name**: robot_status_all2_req
- **Description**: Query Batch Data 2
- **JSON Data Area**: See the table below

all2 is designed to batch obtain frequently updated or relatively real-time data (such as location, speed, etc.) through a single request, including 1004, 1005, 1006, 1009, 1010, 1011, 1012, 1013, 1014, 1016, 1017, 1020, 1050

| Field Name | Type | Description | Defaultable |
|---|---|---|---|
| return_laser | boolean | Whether to return laser data (i.e., data of 1009), true = return, false = do not return, default is return | Yes |

### Request Example

```
// Return all data
5A 01 00 01 00 00 00 00 04 4D 00 00 00 00 00 00
```

```json
{"return_laser":false}
```

```
5A 01 00 01 00 00 00 16 04 4D 00 00 00 00 00 00
7B 22 72 65 74 75 72 6E 5F 6C 61 73 65 72 22 3A 
66 61 6C 73 65 7D
```

## Response

- **Number**: 11101 (0x2B5D)
- **Name**: robot_status_all2_res
- **Description**: Response for Querying Batch Data 2
- **JSON Data Area**: See the table below

If there are Attribute–Value Pairs in the JSON Object of the response data area that are not mentioned in the API, they can be directly ignored without the need to concern about their meanings, and this will not be repeated below.

| Field Name | Type | Description | Defaultable |
|---|---|---|---|
| mode | number | Robot operating mode, Manual Mode = 0, Automatic Mode = 1 | Yes |
| x | number | The x-coordinate of the robot, unit: m | Yes |
| y | number | The y-coordinate of the robot, unit: m | Yes |
| angle | number | The angle coordinate of the robot, unit: rad | Yes |
| confidence | number | Robot Position Confidence Level, range [0, 1] | Yes |
| current_station | string | ID of the site where the robot is currently located. This check is strict: the robot must be very close to a site (<30 cm, adjustable via the CurrentPointDist parameter); otherwise, the value is an empty string, meaning the robot is not at any site. | Yes |
| last_station | string | ID of the previous station where the robot was located | Yes |
| vx | number | The actual velocity of the robot in the x-direction of the robot coordinate system, with the unit of m/s | Yes |
| vy | number | The actual velocity of the robot in the y-direction of the robot coordinate system, with the unit of m/s | Yes |
| w | number | The actual angular velocity of the robot in the robot coordinate system (i.e., clockwise rotation is negative, counterclockwise rotation is positive), unit: rad/s | Yes |
| steer | number | Current steering wheel angle of the single steering wheel robot, unit: rad | Yes |
| spin | number | Angle of the robot's tray (if present), unit: rad | Yes |
| r_vx | number | The velocity received by the robot in the x-direction of the robot coordinate system, with the unit of m/s | Yes |
| r_vy | number | The velocity received by the robot in the y-direction of the robot coordinate system, with the unit of m/s | Yes |
| r_w | number | The angular velocity received by the robot in the robot coordinate system (i.e., clockwise rotation is negative, counterclockwise rotation is positive), with the unit of rad/s | Yes |
| r_steer | number | Steering wheel angle received by the single steering wheel robot, unit: rad | Yes |
| r_spin | number | The rotation speed of the received tray (if any) of the pallet robot, unit: rad/s | Yes |
| steer_angles | array[number] | The current steering angle of the multi-steering wheel robot. For dual or multi-steering wheels, the angle order is sorted according to the order in the model file, with the unit being rad | Yes |
| r_steer_angles | array[number] | Steering angles received by the multi-steering wheel robot, for dual steering wheels = [front steering wheel angle, rear steering wheel angle], unit: rad | Yes |
| is_stop | boolean | Is the robot chassis stationary (walking motor)? | Yes |
| blocked | boolean | Is the robot blocked? | Yes |
| block_reason | number | Reasons for being blocked, 0 = Ultrasonic, 1 = Laser, 2 = Fallingdown (fall prevention sensor), 3 = Collision (collision sensor), 4 = Infrared (infrared sensor), 5 = Lock (vehicle locking switch), 6 = Dynamic obstacle, 7 = Virtual laser point, 8 = 3D camera | Yes |
| block_x | number | x-coordinate of the position of the nearest obstacle, unit: m | Yes |
| block_y | number | y-coordinate of the position of the nearest obstacle, unit: m | Yes |
| block_ultrasonic_id | number | The ID number of the ultrasound that has been blocked, which is only meaningful when block_reason = 0 | Yes |
| block_di | number | The id number of the DI where blocking occurred, only meaningful when block_reason = 2, 3, 4 | Yes |
| slowed | boolean | Whether the robot decelerates | Yes |
| slow_reason | number | Reasons for deceleration, 0 = Ultrasonic, 1 = Laser, 2 = Fallingdown (fall prevention sensor), 3 = Collision (collision sensor), 4 = Infrared (infrared sensor), 5 = Lock (vehicle locking switch), 6 = Dynamic obstacle, 7 = Virtual laser point, 8 = 3D camera | Yes |
| slow_x | number | The x-coordinate of the position of the nearest obstacle causing deceleration, unit: m | Yes |
| slow_y | number | The y-coordinate of the position of the nearest obstacle causing deceleration, unit: m | Yes |
| slow_ultrasonic_id | number | The ultrasonic ID number where deceleration occurs, only meaningful when slow_reason = 0 | Yes |
| slow_di | number | The id number of the DI where deceleration occurs, which is only meaningful when slow_reason = 2, 3, 4 | Yes |
| lasers | array | Laser point cloud data | Yes |
| path | array[array[number]], where each element in the array is also an array containing two numbers, x and y, representing the coordinates of a path point in the world coordinate system | The path point data in order, when connected sequentially, is the path planned by the robot | Yes |
| area_ids | array[string] | An array of the IDs of the areas where the robot is located (since areas on the map can overlap, the robot may be in multiple areas simultaneously), and the array may be empty | Yes |
| emergency | boolean | true indicates that the emergency stop button is in the activated state (pressed), and false indicates that the emergency stop button is in the deactivated state (pulled out) | Yes |
| driver_emc | boolean | true indicates that the motor driver has an emergency stop, false indicates that the motor driver has not had an emergency stop | Yes |
| DI | array[Object] | id: corresponding ID number<br>source: source<br>normal = normal DI<br>virtual = virtual DI<br>modbus = modbus DI<br>status: indicates high or low level<br>true = high level<br>false = low level<br>valid: whether the corresponding DI is enabled<br>true = enabled<br>false = disabled | Yes |
| DO | array[Object] | id: corresponding ID number<br>source: source<br>normal = normal DO<br>modbus = modbus DO<br>status: indicates high or low level<br>true = high level<br>false = low level | Yes |
| yaw | number | Yaw angle, unit: rad | Yes |
| roll | number | Roll angle, unit: rad | Yes |
| pitch | number | Pitch angle, unit: rad | Yes |
| ultrasonic_nodes | array[object] | Ultrasonic node data | Yes |
| pgvs | array[object] | QR code recognition data | Yes |
| task_status | number | 0 = NONE, 1 = WAITING (this state is currently impossible), 2 = RUNNING, 3 = SUSPENDED, 4 = COMPLETED, 5 = FAILED, 6 = CANCELED | Yes |
| task_type | number | Navigation type, 0 = no navigation, 1 = free navigation to any point, 2 = free navigation to a site, 3 = path navigation to a site, 7 = translational and rotational motion, 100 = other | Yes |
| target_id | string | The current navigation destination site, this field is only valid when task_type is 2 or 3. When task_status is RUNNING, it indicates that the navigation to this site is in progress; when task_status is COMPLETED, it indicates that the site has been reached; when task_status is FAILED, it indicates that the navigation to this site has failed; when task_status is SUSPENDED, it indicates that the navigation to this site has been suspended. | Yes |
| target_point | array[number] | The coordinate point to navigate to currently is an array containing three elements, representing the x, y, and r coordinates in the world coordinate system respectively. This field is only valid when task_type is 1. When task_status is RUNNING, it indicates that the navigation to this coordinate point is in progress; when task_status is COMPLETED, it means that the coordinate point has been reached; when task_status is FAILED, it means that the navigation to this coordinate point has failed; when task_status is SUSPENDED, it means that the navigation to this coordinate point has been paused. | Yes |
| finished_path | array[string] | Stations already passed on the current navigation path, an array of stations, this field is only valid when task_type is 3 or 4. All intermediate points already passed will be listed here. | Yes |
| unfinished_path | array[string] | Stations on the current navigation path that have not yet been passed, represented as an array of stations, are only valid when task_type is 3 or 4. All intermediate points that have not yet been passed will be listed here. | Yes |
| fatals | array[object] | Alarm Code Fatal array, all occurrences of Fatal alarms will appear in the data | Yes |
| errors | array[object] | Alarm Code Error array, all occurrences of Error alarms will appear in the data | Yes |
| warnings | array[object] | Alarm Code Warning array, all occurrences of Warning alarms will appear in the data | Yes |
| notices | array[object] | Notice array, all occurrences of Notice alarms will appear in the data | Yes |
| ret_code | number | API Error Code | Yes |
| create_on | string | API Upload Timestamp | Yes |
| err_msg | string | Error message | Yes |

### Response Example

```json
{
  "DI": [
    {
      "id": 0,
      "source": "normal",
      "status": true,
      "valid": true
    },
    {
      "id": 1,
      "source": "normal",
      "status": true,
      "valid": true
    },
    {
      "id": 2,
      "source": "normal",
      "status": true,
      "valid": true
    },
    {
      "id": 3,
      "source": "normal",
      "status": true,
      "valid": true
    },
    {
      "id": 4,
      "source": "normal",
      "status": true,
      "valid": true
    },
    {
      "id": 5,
      "source": "normal",
      "status": true,
      "valid": true
    },
    {
      "id": 6,
      "source": "normal",
      "status": true,
      "valid": true
    },
    {
      "id": 7,
      "source": "normal",
      "status": true,
      "valid": true
    },
    {
      "id": 8,
      "source": "normal",
      "status": true,
      "valid": true
    }
  ],
  "DO": [
    {
      "id": 0,
      "source": "normal",
      "status": true
    },
    {
      "id": 1,
      "source": "normal",
      "status": false
    },
    {
      "id": 2,
      "source": "normal",
      "status": false
    },
    {
      "id": 3,
      "source": "normal",
      "status": false
    },
    {
      "id": 4,
      "source": "normal",
      "status": false
    },
    {
      "id": 5,
      "source": "normal",
      "status": true
    },
    {
      "id": 6,
      "source": "normal",
      "status": true
    },
    {
      "id": 7,
      "source": "normal",
      "status": true
    },
    {
      "id": 8,
      "source": "normal",
      "status": true
    }
  ],
  "angle": 3.0178,
  "area_ids": [],
  "block_x": 1.1998,
  "block_y": -1.4924,
  "blocked": false,
  "brake": false,
  "confidence": 0.9039,
  "current_station": "",
  "di_max_node": 24,
  "do_max_node": 16,
  "driver_emc": false,
  "electric": false,
  "emergency": false,
  "errors": [],
  "fatals": [],
  "finished_path": [],
  "last_station": "LM3",
  "mode": 1,
  "notices": [],
  "path": [],
  "pgvs": [],
  "pitch": 0.12391837522712172,
  "r_spin": 0,
  "r_steer": 0,
  "r_vx": 1,
  "r_vy": 0,
  "r_w": 0.0041,
  "ret_code": 0,
  "roll": 0.12391837522712172,
  "running_status": 1,
  "slowed": false,
  "soft_emc": false,
  "spin": 0,
  "steer": 0,
  "target_dist": 0,
  "target_id": "1",
  "task_status": 2,
  "task_type": 3,
  "ultrasonic_nodes": [],
  "unfinished_path": [
    "LM1"
  ],
  "vx": 1.0303,
  "vy": 0,
  "w": 0.1801,
  "warnings": [],
  "x": 1.7051,
  "y": -0.174,
  "yaw": -1.6249016401331637
}
```
