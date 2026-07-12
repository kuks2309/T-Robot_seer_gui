# Query Batch Data 1

> Source: https://seer-group.feishu.cn/wiki/OaSjwOHceiOl1ikzcISc03dJn5O (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Number**: 1100 (0x044C)
- **Name**: robot_status_all1_req
- **Description**: Query Batch Data 1
- **JSON Data Area**: See the table below

all1 is used to batch obtain most of the previously mentioned status data through a single request, including 1000, 1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010, 1011, 1012, 1013, 1014, 1015, 1016, 1017, 1019, 1020, 1021, 1022, 1025, 1027, 1028, 1029, 1030, 1050, 1051, etc.

| Field Name | Type | Description | Defaultable |
|---|---|---|---|
| keys | array[string] | Only returns the specified key-value pairs in the array; if not specified, returns all data | Yes |
| return_laser | boolean | Whether to return laser data (i.e., data of 1009), true = return, false = do not return, default is return | Yes |
| return_beams3D | boolean | Whether to return multi-line laser data (i.e., the multi-line data in 1009), true = return, false = do not return, default is do not return | Yes |
| return_mid360 | boolean | Whether to return mid360 data, true = return, false = do not return, default is do not return (Removed in 3.4.6.1802 and later) | Yes |
| timeout | int | represents the timeout period until the next request. The next request will reset the "timeout" time of the previous request. After a timeout without a query, a warning (55011) will be reported. | Yes |
| language | string |  | Yes |

### Request Example

```
5A 01 00 01 00 00 00 00 04 4C 00 00 00 00 00 00
```

```json
{
  "keys": ["last_station", "current_map"],
  "return_laser": false,
  "return_beams3D": false,
  "return_mid360": true
}
```

```
//Hexadecimal message
5A 01 00 01 00 00 00 53 04 4C 00 00 00 00 00 00
7B 22 6B 65 79 73 22 3A 5B 22 6C 61 73 74 5F 73
74 61 74 69 6F 6E 22 2C 22 63 75 72 72 65 6E 74
5F 6D 61 70 22 5D 2C 22 72 65 74 75 72 6E 5F 6C
61 73 65 72 22 3A 66 61 6C 73 65 2C 22 72 65 74
75 72 6E 5F 62 65 61 6D 73 33 44 22 3A 66 61 6C
73 65 7D
```

## Response

- **Number**: 11100 (0x2B5C)
- **Name**: robot_status_all1_res
- **Description**: Response for querying batch data 1
- **JSON Data Area**: See the table below

If there are Attribute–Value Pairs in the JSON Object of the response data area that are not mentioned in the API, they can be directly ignored without the need to concern about their meanings, and this will not be repeated below

| Field Name | Type | Description | Defaultable |
|---|---|---|---|
| odo | number | Cumulative driving mileage, unit: m | Yes |
| today_odo | number | Today's cumulative driving mileage, unit: m | Yes |
| time | number | This running time (time from startup to the current moment), unit: ms | Yes |
| total_time | number | Accumulated running time, unit: ms | Yes |
| controller_temp | number | Controller Temperature, Unit: ℃ | Yes |
| controller_humi | number | Controller humidity, unit % | Yes |
| controller_voltage | number | Controller Voltage, unit V | Yes |
| x | number | Robot's x-coordinate, unit: m | Yes |
| y | number | The y-coordinate of the robot, unit: m | Yes |
| angle | number | Angle coordinate of the robot, unit: rad | Yes |
| confidence | number | Robot Position Confidence Level, range [0, 1] | Yes |
| current_station | string | The ID of the current station where the robot is located (this judgment is relatively strict, and the robot must be very close to a certain station (<30cm, this distance can be configured through the CurrentPointDist parameter), otherwise it is an empty string, i.e., not in any site) | Yes |
| last_station | string | ID of the previous station where the robot was located | Yes |
| vx | number | The actual velocity of the robot in the x-direction of the robot coordinate system, with the unit of m/s | Yes |
| vy | number | The actual velocity of the robot in the y-direction of the robot coordinate system, with the unit of m/s | Yes |
| w | number | The actual angular velocity of the robot in the robot coordinate system (i.e., clockwise rotation is negative, counterclockwise rotation is positive), unit: rad/s | Yes |
| steer | number | Current steering wheel angle of the single steering wheel robot, unit: rad | Yes |
| spin | number | Angle of the tray (if present) relative to the robot, unit: rad | Yes |
| r_vx | number | The speed received by the robot in the x-direction of the robot coordinate system, with the unit of m/s | Yes |
| r_vy | number | The velocity received by the robot in the y-direction of the robot coordinate system, with the unit of m/s | Yes |
| r_w | number | The angular velocity received by the robot in the robot coordinate system (i.e., clockwise rotation is negative, counterclockwise rotation is positive), unit: rad/s | Yes |
| r_steer | number | Steering wheel angle received by the single steering wheel robot, unit: rad | Yes |
| r_spin | number | The rotational speed of the received tray (if any) of the pallet robot, unit: rad/s | Yes |
| steer_angles | array[number] | The current steering angle of the multi-steering wheel robot, the angle order of dual or multi-steering wheels is sorted according to the order in the model file, unit: rad | Yes |
| r_steer_angles | array[number] | Steering angle received by multi-steering wheel robot, for dual steering wheels = [front steering wheel angle, rear steering wheel angle], unit: rad | Yes |
| is_stop | boolean | Is the robot chassis stationary (walking motor)? | Yes |
| blocked | boolean | Is the robot blocked? | Yes |
| block_reason | number | Reasons for being blocked, 0 = Ultrasonic, 1 = Laser, 2 = Fallingdown (fall prevention sensor), 3 = Collision (collision sensor), 4 = Infrared (infrared sensor), 5 = Lock (vehicle locking switch), 6 = Dynamic obstacle, 7 = Virtual laser point, 8 = 3D camera | Yes |
| block_x | number | x-coordinate of the position of the nearest obstacle, unit: m | Yes |
| block_y | number | y-coordinate of the position of the nearest obstacle, unit: m | Yes |
| block_ultrasonic_id | number | The ID number of the ultrasound that has been blocked, which is only meaningful when block_reason = 0 | Yes |
| block_di | number | The id number of the DI where blocking occurs, which is only meaningful when block_reason = 2, 3, or 4 | Yes |
| block_id | number | ID number of the DI that has been blocked | Yes |
| slowed | boolean | Whether the robot decelerates | Yes |
| slow_reason | number | Reasons for deceleration, 0 = Ultrasonic, 1 = Laser, 2 = Fallingdown (fall prevention sensor), 3 = Collision (collision sensor), 4 = Infrared (infrared sensor), 5 = Lock (vehicle locking switch), 6 = Dynamic obstacle, 7 = Virtual laser point, 8 = 3D camera | Yes |
| slow_x | number | The x-coordinate of the position of the nearest obstacle causing deceleration, unit: m | Yes |
| slow_y | number | The y-coordinate of the position of the nearest obstacle causing deceleration, unit: m | Yes |
| slow_ultrasonic_id | number | Ultrasound ID number where deceleration occurred, only meaningful when slow_reason = 0 | Yes |
| slow_di | number | The id number of the DI where deceleration occurs, which is only meaningful when slow_reason = 2, 3, 4 | Yes |
| slow_id | number | ID number of the DI where deceleration occurs | Yes |
| battery_level | number | Robot battery level, range [0, 1] | Yes |
| battery_temp | number | Robot battery temperature, unit: ℃ | Yes |
| charging | boolean | Is the battery charging? | Yes |
| voltage | number | Voltage, unit V | Yes |
| current | number | Current, unit A | Yes |
| max_charge_voltage | number | Maximum voltage allowed for charging (-1 = this battery does not support this function), unit V | Yes |
| max_charge_current | number | Maximum current allowed for charging (-1 = this battery does not support this function), unit A | Yes |
| manual_charge | boolean | Only indicates whether the robot is connected to the manual charger, does not guarantee whether the power is on, and cannot move when connected to the manual charger (only SRC-2000 Support) | Yes |
| auto_charge | boolean | Only indicates whether the robot is connected to the automatic charging station, does not guarantee whether the power is on (only SRC-2000 Support) | Yes |
| battery_cycle | number | Number of battery cycles (obtained from the battery BMS, accuracy not guaranteed) | Yes |
| lasers | array | Laser point cloud data | Yes |
| path | array[array[number]], where each element in the array is also an array containing two numbers, x and y respectively, representing the coordinates of a path point in the world coordinate system | The path point data in order, when connected sequentially, is the path planned by the robot | Yes |
| area_ids | array[string] | An array of the IDs of the regions where the robot is located (since regions on the map can overlap, the robot may be in multiple regions simultaneously), and the array may be empty | Yes |
| emergency | boolean | true indicates that the emergency stop button is in the activated state (pressed), and false indicates that the emergency stop button is in the non-activated state (pulled out) | Yes |
| driver_emc | boolean | true indicates that the motor driver has an emergency stop, false indicates that the motor driver has no emergency stop | Yes |
| DI | array[Object] | id: corresponding ID number<br>source: source<br>normal = normal DI<br>virtual = virtual DI<br>modbus = modbus DI<br>status: indicates high or low level<br>true = high level<br>false = low level<br>valid: whether the corresponding DI is enabled<br>true = enabled<br>false = disabled | Yes |
| DO | array[Object] | id: corresponding ID number<br>source: source<br>normal = normal DO<br>modbus = modbus DO<br>status: indicates high or low level<br>true = high level<br>false = low level | Yes |
| yaw | number | Yaw angle, unit: rad | Yes |
| roll | number | Roll angle, unit: rad | Yes |
| pitch | number | Pitch angle, unit: rad | Yes |
| ultrasonic_nodes | array[object] | Ultrasonic node data | Yes |
| pgvs | array[object] | QR code recognition data | Yes |
| task_status | number | 0 = NONE, 1 = WAITING (this state is currently impossible), 2 = RUNNING, 3 = SUSPENDED, 4 = COMPLETED, 5 = FAILED, 6 = CANCELED | Yes |
| task_type | number | Navigation type, 0 = no navigation, 1 = free navigation to any point, 2 = free navigation to a site, 3 = path navigation to a site, 7 = translational and rotational movement, 100 = other | Yes |
| target_id | string | The current navigation destination site. This field is only valid when task_type is 2 or 3. When task_status is RUNNING, it indicates that the navigation to this site is in progress; when task_status is COMPLETED, it indicates that the site has been reached; when task_status is FAILED, it indicates that the navigation to this site has failed; when task_status is SUSPENDED, it indicates that the navigation to this site has been paused. | Yes |
| target_point | array[number] | The coordinate point to navigate to currently is an array containing three elements, representing the x, y, and r coordinates in the world coordinate system respectively. This field is only valid when task_type is 1. When task_status is RUNNING, it indicates that the navigation to this coordinate point is in progress; when task_status is COMPLETED, it indicates that the coordinate point has been reached; when task_status is FAILED, it indicates that the navigation to this coordinate point has failed; when task_status is SUSPENDED, it indicates that the navigation to this coordinate point has been paused. | Yes |
| finished_path | array[string] | Stations already passed on the current navigation path, an array of stations, this field is only valid when task_type is 3 or 4. All intermediate points already passed will be listed here | Yes |
| unfinished_path | array[string] | Stations on the current navigation path that have not yet been passed, an array of stations, this field is only valid when task_type is 3 or 4. All intermediate points that have not yet been passed will be listed here | Yes |
| reloc_status | number | 0 = RELOC_INIT(Relocation Initialization), 1 = RELOC_SUCCESS(Relocation Success), 2 = RELOC_RELOCING(Relocating)<br>For detailed instructions, please refer to: Query Robot Localization Status | Yes |
| loadmap_status | number | 0 = FAILED(Failed to load map), 1 = SUCCESS(Successfully loaded map), 2 = LOADING(Currently loading map) | Yes |
| slam_status | number | 0 = Not scanning, 1 = Scanning (offline), 2 = Real-time scanning (SLAM), 3 = 3D scanning (offline), 4 = Real-time 3D scanning | Yes |
| tasklist_status | object | The content is in JSON format for Message_TaskStatus in message_task.proto | Yes |
| fork_height | number | Fork height, unit: m | Yes |
| fork_height_in_place | boolean | Is the fork height in position? true = in position, false = not in position | Yes |
| fork_auto_flag | boolean | Forklift control mode (switched via physical buttons on the forklift), true = automatic control (controller control), false = manual control (steering wheel driving) | Yes |
| forward_val | number | Forward and backward travel distance of the fork, unit: m | Yes |
| forward_in_place | boolean | Whether the fork forward and backward movement is in place, true = in place, false = not in place | Yes |
| roller_mode | boolean | Operating mode, false = manual, true = automatic | Yes |
| roller_state | number | Operating Status, 0x01 = Standby, 0x02 = In Execution, 0x03 = Execution Completed, 0xFF = Execution Failed | Yes |
| roller_enable | boolean | Whether the roller is enabled, false = not enabled, true = enabled | Yes |
| roller_error_code | number | Roller Error Code | Yes |
| roller_isFull | boolean | Whether there is material on the roller, false = no material, true = material present | Yes |
| roller_speed | number | Roller motor speed | Yes |
| roller_emc | boolean | Whether the roller has emergency stopped, false = not emergency stopped, true = emergency stopped | Yes |
| jack_mode | boolean | Operating mode, false = manual, true = automatic | Yes |
| jack_state | number | Operating status, 0x00 = Rising, 0x01 = Rising in place, 0x02 = Descending, 0x03 = Descending in place, 0x04 = Stopped, 0xFF = Execution failed | Yes |
| jack_enable | boolean | Whether jacking is enabled, false = not enabled, true = enabled | Yes |
| jack_error_code | number | Jacking Error Code | Yes |
| jack_isFull | boolean | Is there material on the jacking mechanism? false = no material, true = material present | Yes |
| jack_speed | number | Jacking mechanism motor speed, unit: mm/s | Yes |
| jack_emc | boolean | Whether the jacking mechanism is in an emergency stop state, false = not in emergency stop, true = in emergency stop | Yes |
| jack_height | number | Current jacking height, unit: m | Yes |
| jack_load_times | number | Number of jacking operations | Yes |
| peripheral_data | array[number] | User-defined data in peripherals | Yes |
| dispatch_mode | number | 0 = Standalone Mode, 1 = Scheduling Mode | Yes |
| fatals | array[object] | Alarm Code Fatal array, all occurrences of Fatal alarms will appear in the data | Yes |
| errors | array[object] | Alarm Code Error array, all Error alarms that occur will appear in the data | Yes |
| warnings | array[object] | Alarm Code Warning array, all occurrences of Warning alarms will appear in the data | Yes |
| notices | array[object] | Notice array, all occurrences of Notice alarms will appear in the data | Yes |
| fatals_solution | array[object] | Array of solutions for alarm code Fatal, all occurrences of Fatal alarms will appear in the data, > 3.4.6.8 | Yes |
| errors_solution | array[object] | Array of solutions for alarm code Error, all occurrences of Error alarms will appear in the data, > 3.4.6.8 | Yes |
| warnings_solution | array[object] | Array of solutions for the Warning alarm code, all occurrences of the Warning alarm will appear in the data, > 3.4.6.8 | Yes |
| notices_solution | array[object] | Array of solutions for alarm code Notice, all occurrences of Notice alarms will appear in the data, > 3.4.6.8 | Yes |
| current_map | string | Current map name (When switching maps, the map name will be updated after the map parsing is completed but before the map switch is finished. It is recommended to use it in conjunction with the map loading status loadmap_status) | Yes |
| current_map_md5 | string | Current Map MD5 Value | Yes |
| goods_region | object | Goods shape, which includes the goods name name:string and goods point information point:json array. If the array is empty or goods_region does not exist, it indicates no goods. If it is non-empty, it indicates there are goods. Currently, the points in the goods_region array describe a rectangle, with the array length being 4. The points are arranged counterclockwise. The first point is the top-left point in the goods coordinate system.<br>Assuming the length of the shelf is L, the width is W, the vehicle body coordinates are 0,0,0, and when the goods coincide with the vehicle body coordinates, then the goods_region array is: [[L/2, W/2],[-L/2, W/2], [-L/2, -W/2],[L/2, -W/2]] | Yes |
| ssid | string | SSID of the currently connected Wi-Fi (the robot needs to support Wi-Fi connection and be already connected; otherwise, it will be empty) | Yes |
| rssi | number | Signal strength of the currently connected Wi-Fi, 0-100 percentage (the robot needs to support Wi-Fi connection and be already connected; otherwise, it is 0) | Yes |
| current_ip | string | Current IP (another IP address other than 192.168.192.5) | Yes |
| MAC | string | MAC address of the robot wireless Client (only for SRC-2000 Controller is valid), formatted as XXXXXXXXXXXX with no separator in the middle | Yes |
| rfids | array[int] | All scanned RFID tag IDs, or an empty array if no RFID tags are scanned | Yes |
| battery_user_data | string | Battery User-Defined Data | Yes |
| vehicle_id | string | Robot Name | Yes |
| robot_note | string | Robot Remarks | Yes |
| move_status_info | string | Additional Information for Navigation Task | Yes |
| transparent_data | object | Pass-through data information | Yes |
| containers | object array | Carton Status (only meaningful for carton transfer autonomous robots) | Yes |
| mid360-data | array[float] | mid360 point cloud data | Yes |
| current_lock | object | To query the current owner of control rights, refer to 1060 | Yes |
| loc_method | number | 0 = Natural contour positioning<br>1 = Reflective column positioning<br>2 = QR code positioning<br>3 = Odometry mode<br>4 = 3D positioning<br>5 = Sky code positioning<br>6 = Feature positioning<br>7 = 3D feature positioning<br>8 = 3D KF positioning | Yes |
| ret_code | number | API Error Code | Yes |
| create_on | string | API Upload Timestamp | Yes |
| err_msg | string | Error Message | Yes |

### Response Example

```json
{
    "19204": 1,
    "19204_ip": [
        "192.168.192.55",
        "192.168.4.236",
        "192.168.4.241",
        "192.168.4.59",
        "192.168.4.84"
    ],
    "DI": [{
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
        },
        {
            "id": 9,
            "source": "normal",
            "status": true,
            "valid": true
        },
        {
            "id": 10,
            "source": "normal",
            "status": true,
            "valid": true
        }
    ],
    "DO": [{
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
        }
    ],
    "MAC": "8A54D1848DCC",
    "angle": 3.0294,
    "block_x": -1.6795,
    "block_y": 0.5164,
    "blocked": false,
    "brake": false,
    "calib_status": {
        "desc": "No calibration task",
        "status": 0
    },
    "charging": false,
    "confidence": 0.9806,
    "correction_errs": [-0.00008646898603853969,
        0.0002113406009003569,
        1.0012185057479304
    ],
    "current_ip": "192.168.192.5",
    "current_lock": {
        "locked": false
    },
    "current_map": "20210115160931443",
    "current_map_md5": "e77a4eab89ba906668ab4e55f53a6e2c",
    "current_station": "CP2",
    "di_max_node": 24,
    "do_max_node": 16,
    "finished_path": [
        "LM1"
    ],
    "fork_auto_flag": true,
    "fork_height_in_place": false,
    "forward_in_place": false,
    "forward_val": 0,
    "head": 0.42,
    "hook_angle": 0,
    "errors_solution":[

    ],
    "fatals_solution":[

    ],
    "notices_solution":[
        {
            "57002":{
                "describe":"describe of 57002 ...",
                "method":"method of 57002 ...",
                "reason":"reason of 57002 ..."
            }
        }
    ],
    "warnings_solution":[

    ],
    "fatals": [
            {
              "50000": 1497698400,
              "desc": "xxxxx",
              "times": 1
            }
          ],
          "errors": [
            {
              "52201": 1497698402,
              "desc": "xxxxx",
              "times": 1
            },
            {
              "52118": 1497698404,
              "desc": "xxxxx",
              "times": 1
            }
          ],
          "warnings": [
            {
              "54003": 1497698405,
              "desc": "xxxxx",
              "times": 1
            }
          ],
          "notices": [
            {
              "56000": 1497698505,
              "desc": "xxxxx",
              "times": 20
            }
          ],
    "hook_clamping_state": false,
    "hook_emc": false,
    "hook_enable": false,
    "hook_isFull": false,
    "hook_mode": false,
    "hook_state": 0,
    "in_forbidden_area": false,
    "is_stop": false,
    "jack_emc": false,
    "jack_enable": false,
    "jack_error_code": 0,
    "jack_height": 0,
    "jack_isFull": false,
    "jack_load_times": 2,
    "jack_mode": false,
    "jack_speed": 0,
    "jack_state": 0,
    "lasers": [{
        "beams": [{
                "angle": -90,
                "dist": 2.753,
                "rssi": 44.496,
                "valid": true
            },
            {
                "angle": -89.6143,
                "dist": 2.742,
                "rssi": 44.6069,
                "valid": true
            },
            {
                "angle": -89.1,
                "dist": 2.754,
                "rssi": 44.4994,
                "valid": true
            },
            {
                "angle": -88.5857,
                "dist": 2.742,
                "rssi": 44.756,
                "valid": true
            },
            {
                "angle": -88.0714,
                "dist": 2.761,
                "rssi": 44.3744,
                "valid": true
            },
            {
                "angle": -87.5571,
                "dist": 2.757,
                "rssi": 44.6592,
                "valid": true
            },
            {
                "angle": -87.0429,
                "dist": 2.748,
                "rssi": 44.7771,
                "valid": true
            },
            {
                "angle": -86.5286,
                "dist": 2.753,
                "rssi": 44.6453,
                "valid": true
            },
            {
                "angle": -86.0143,
                "dist": 2.761,
                "rssi": 44.8226,
                "valid": true
            },
            {
                "angle": -85.5,
                "dist": 2.757,
                "rssi": 45.1073,
                "valid": true
            },
            {
                "angle": -85.1143,
                "dist": 2.761,
                "rssi": 44.5238,
                "valid": true
            },
            {
                "angle": 60.5571,
                "dist": 1.137,
                "rssi": 46.0842,
                "valid": true
            },
            {
                "angle": 61.0714,
                "dist": 1.14,
                "rssi": 45.9568,
                "valid": true
            },
            {
                "angle": 61.5857,
                "dist": 1.165,
                "rssi": 46.1372,
                "valid": true
            },
            {
                "angle": 79.0714,
                "dist": 1.384,
                "rssi": 45.4692,
                "valid": true
            },
            {
                "angle": 89.1,
                "dist": 1.368,
                "rssi": 103.0789,
                "valid": true
            },
            {
                "angle": 89.6143,
                "dist": 1.362,
                "rssi": 105.997,
                "valid": true
            }
        ],
        "device_info": {
            "device_name": "laser",
            "max_angle": 90,
            "max_range": 30,
            "min_angle": -90,
            "pub_step": 0.5,
            "real_step": 0.5,
            "scan_freq": 30
        },
        "header": {
            "data_nsec": "966597904606000",
            "frame_id": "PepperlR2000-HD-TCP",
            "pub_nsec": "966597904606500"
        },
        "install_info": {
            "upside": true,
            "x": 0.3386,
            "z": 0.229
        },
        "use_forLoc": true
    }],
    "last_station": "LM1",
    "loadmap_status": 1,
    "loc_state": 0,
    "mode": 1,
    "model_md5": "3ec73a093211d2b1987d1a085944d0c8",
    "odo": 134766.944,
    "pitch": 0.11170107379211278,
    "point_cloud": null,
    "r_spin": 0,
    "r_steer": 0,
    "r_steer_angles": [
        0
    ],
    "r_vx": 0.02,
    "r_vy": 0,
    "r_w": 0.0008,
    "radius": 0,
    "ref_pos": [{
        "type": "cylinder",
        "width": 0.08,
        "x": -1.5212,
        "y": 0.1804
    }],
    "reliabilities": [
        0.9896586782861317,
        0,
        0,
        0.9716049382716068
    ],
    "reloc_status": 1,
    "removed_regions": [],
    "ret_code": 0,
    "rfids": [],
    "robot_note": "",
    "robot_region": {
        "name": "",
        "point": [{
                "x": -1.3296384614432126,
                "y": -0.21090255905554606
            },
            {
                "x": -0.5346855105804782,
                "y": -0.30062326967818387
            },
            {
                "x": -0.4494508354889723,
                "y": 0.4545820336414137
            },
            {
                "x": -1.2444037863517066,
                "y": 0.5443027442640516
            }
        ]
    },
    "containers": [{
        "container_name": "1",
        "desc": "first good",
        "goods_id": "good1",
        "has_goods": true
    }, {
        "container_name": "2",
        "desc": "",
        "goods_id": "",
        "has_goods": false
    }],
    "joystick_state": 0 //0 means the handle is not inserted, 1 means it is inserted but not activated, and 2 means the handle is activated.
    "mid360-data": [
                  [1.0, 1.1],
                  [2.0, 2.1],
                  [3.0, 3.1],
                  [4.0, 4.1]
          ]
}
```
