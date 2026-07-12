# Robot Push

> Source: https://seer-group.feishu.cn/wiki/OF7UwiSovixbWlkPKqOcU3VXnSh (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Push API

> Note: This API is used for the robot to actively push data to the connected Client.
> If there are Attribute–Value Pairs in the JSON Object of the response data area that are not mentioned in the API, they can be directly ignored without needing to concern about their meanings, and this will not be repeated below.

- **Number**: 19301 (0x4B65)
- **Name**: robot_push
- **Description**: Robot Data Push
- **JSON Data Area**: See the table below

| Field Name | Type | Description | Defaultable |
|---|---|---|---|
| controller_temp | number | Controller Temperature, Unit: °C | Yes |
| x | number | The x-coordinate of the robot, unit: m | Yes |
| y | number | The y-coordinate of the robot, unit: m | Yes |
| angle | number | Angle coordinate of the robot, unit: rad | Yes |
| current_station | string | ID of the nearest site to the robot. This check is strict: the robot must be very close to a site. The distance can be adjusted via the CurrentPointDist parameter, which defaults to 0.3 m. If the robot is farther than this distance from all sites, this field will be an empty string. To obtain the last completed site, you can take the last element of the finished_path array.<br>(An image on the original page could not be exported.)<br>Note: In the example shown in the figure above, when the robot moves from AP1 to AP2 and gets close to AP3 in the middle, current_station will return 3. | Yes |
| vx | number | The actual speed of the robot in the x-direction of the robot coordinate system, with the unit of m/s | Yes |
| vy | number | The actual velocity of the robot in the y-direction of the robot coordinate system, with the unit of m/s | Yes |
| w | number | The actual angular velocity of the robot in the robot coordinate system (i.e., clockwise rotation is negative, counterclockwise rotation is positive), unit: rad/s | Yes |
| steer | number | Current steering wheel angle of the single steering wheel robot, unit: rad | Yes |
| blocked | boolean | Is the robot blocked? | Yes |
| battery_level | number | Robot battery level,<br>Range [0, 1] | Yes |
| charging | boolean | Is the battery charging? | Yes |
| emergency | boolean | true indicates that the emergency stop button is in the activated state (pressed), and false indicates that the emergency stop button is in the non-activated state (pulled out) | Yes |
| DI | array[Object] | id: corresponding ID number<br>source: source<br>normal = normal DI<br>virtual = virtual DI<br>modbus = modbus DI<br>status: indicates high or low level<br>true = high level<br>false = low level<br>valid: whether the corresponding DI is enabled<br>true = enabled<br>false = disabled | Yes |
| DO | array[Object] | id: corresponding ID number<br>source: source<br>normal = normal DO<br>modbus = modbus DO<br>status: indicates high or low level<br>true = high level<br>false = low level | Yes |
| fatals | array[Object] | Alarm Code Fatal array, all occurrences of Fatal alarms will appear in the data | Yes |
| errors | array[Object] | Alarm Code Error array, all Error alarms that occur will appear in the data | Yes |
| warnings | array[Object] | Alarm Code Warning array, all occurrences of Warning alarms will appear in the data | Yes |
| notices | array[Object] | Notice array, all occurrences of Notice alarms will appear in the data | Yes |
| current_map | string | Current map name | Yes |
| vehicle_id | string | Robot Name | Yes |
| create_on | string | Timestamp (2020-10-28T14:29:32.153Z) | Yes |
| requestVoltage | double | Voltage requested for charging. These two variables are in camel case, so don't change them for now to be compatible with the old version of the program | Forklift cannot be defaulted |
| requestCurrent | double | Current requested for charging | Forklift cannot be defaulted |
| brake | boolean | Whether to brake | Yes |
| soft_emc | boolean | Is it in the soft emergency stop status? | Yes |
| task_status_package | object | Returns a list of the robot's last completed task and all incomplete tasks (including failed tasks), refer to 19204 Query API1110 | Yes |
| map | object | Used internally (seed), see map userData for details | Yes |
| charge_spot | object | Status data of forklift automatic charging station | Forklift cannot be defaulted (Deleted after version 3.4.0.0) |
| reloc_status | number | 0 = RELOC_INIT (Relocation Initialization in Progress)<br>1 = RELOC_SUCCESS (Relocation Successful)<br>2 = RELOC_RELOCING (Relocating)<br>3 = LOADMAP_LOADING (Map Loading) | Yes |
| loadmap_status | number | 0 = FAILED(Failed to load map),<br>1 = SUCCESS(Successfully loaded map),<br>2 = LOADING(Currently loading map) | Yes |
| slam_status | number | 0 = No map scanning,<br>1 = Map scanning in progress (offline),<br>2 = Real-time map scanning in progress (SLAM)<br>3 = Currently performing 3D image scanning (offline)<br>4 = Real-time 3D scanning in progress | Yes |
| robot_note | string | Robot Remarks | Yes |
| current_map_md5 | string | Current Map MD5 Value | Yes |
| current_lock | object | To query the current controller, refer to 1060 | Yes |
| confidence | number | Robot Position Confidence Level, range [0, 1] | Yes |
| loc_state | number | 0 = Normal<br>1 = Skidding<br>2 = LowConfidence | Yes |
| update_reason | number | 0 = None<br>1 = OdoUpdate<br>2 = LaserCorrec<br>3 = LaserThenOdo | Yes |
| battery_temp | number | Robot battery temperature, unit: ℃ | Yes |
| battery_user_data | string | Battery User-Defined Data | Yes |
| battery_cycle | number | Battery cycle count (obtained from battery BMS, not guaranteed to be correct) | Yes |
| voltage | number | Voltage, unit V | Yes |
| current | number | Current, unit A | Yes |
| r_vx | number | The velocity received by the robot in the x-direction of the robot coordinate system, with the unit of m/s | Yes |
| r_vy | number | The velocity received by the robot in the y-direction of the robot coordinate system, with the unit of m/s | Yes |
| r_w | number | Angular velocity received by the robot in the robot coordinate system (i.e., clockwise rotation is negative, counterclockwise rotation is positive), unit rad/s | Yes |
| r_steer | number | Steering wheel angle received by the single steering wheel robot, unit: rad | Yes |
| r_spin | number | Rotation speed of the received tray (if any) of the tray robot, unit: rad/s | Yes |
| r_steer_angles | array[number] | Steering angle received by multi-steering wheel robot, dual steering wheels = [front steering wheel angle, rear steering wheel angle], unit: rad | Yes |
| tasklist_status | object | Task chain status JSON object, for details see 3101 | Yes |
| odo | number | Accumulated driving mileage, unit: m | Yes |
| today_odo | number | Today's cumulative driving mileage, unit: m | Yes |
| time | number | This running time (from startup to the current time), unit: ms | Yes |
| total_time | number | Cumulative running time, unit: ms | Yes |
| spin | number | Angle of the robot's tray (if present), unit: rad | Yes |
| motor_info | array[Object] | Motor status information, for details see 1040 | Yes |
| is_stop | boolean | Is the robot chassis stationary (walking motor)? | Yes |
| steer_angles | array[number] | The current steering angle of the multi-steering wheel robot, the angle order of dual or multi-steering wheels is sorted according to the order in the model file, unit: rad | Yes |
| user_objects | object | Robot Obstacle | Yes |
| fork | object | For details on fork-related status, see 1028 | Yes |
| move_status_info | string | Navigation Task Additional Information | Yes |
| area_ids | array[string] | Array of the IDs of the regions where the robot is located (since regions on the map can overlap, the robot may be in multiple regions simultaneously), and the array may be empty | Yes |
| block_x | number | x-coordinate of the position of the nearest obstacle, unit: m | Yes |
| block_y | number | y-coordinate of the position of the nearest obstacle, unit: m | Yes |
| block_reason | number | Reasons for being blocked,<br>0 = Ultrasonic,<br>1 = Laser,<br>2 = Fallingdown (fall prevention sensor),<br>3 = Collision (collision sensor),<br>4 = Infrared (infrared sensor),<br>5 = Lock (vehicle locking switch),<br>6 = Dynamic obstacle,<br>7 = Virtual laser point,<br>8 = 3D camera,<br>9 = Distance sensor,<br>10 = DI Ultrasonic | Yes |
| block_id | number | The ID number of the block occurrence, only meaningful when block_reason = 0, 2, 3, 4, 9, 10<br>New in 3.2.8.0 | Yes |
| slowed | boolean | Whether the robot decelerates | Yes |
| slow_x | number | The x-coordinate of the position of the nearest obstacle causing deceleration, unit: m | Yes |
| slow_y | number | The y-coordinate of the position of the nearest obstacle causing deceleration, unit: m | Yes |
| slow_reason | number | Reasons for deceleration,<br>0 = Ultrasonic,<br>1 = Laser,<br>2 = Fallingdown (fall prevention sensor),<br>3 = Collision (collision sensor),<br>4 = Infrared (infrared sensor),<br>5 = Lock (vehicle locking switch),<br>6 = Dynamic obstacle,<br>7 = Virtual laser point,<br>8 = 3D camera,<br>9 = Distance sensor,<br>10 = DI Ultrasonic | Yes |
| slow_id | number | The ID number of the occurrence of deceleration, only meaningful when slow_reason = 0, 2, 3, 4, 9, 10<br>Newly added in 3.2.8.0 | Yes |
| task_status | number | 0 = NONE,<br>1 = WAITING (this state is currently impossible),<br>2 = RUNNING,<br>3 = SUSPENDED,<br>4 = COMPLETED,<br>5 = FAILED,<br>6 = CANCELED | Yes |
| task_type | number | Navigation type, 0 = no navigation, 1 = free navigation to any point, 2 = free navigation to a site, 3 = path navigation to a site, 7 = translational rotation, 100 = other | Yes |
| target_dist | number | Total length of the remaining path curve, m | Yes |
| target_id | string | The current navigation destination site. This field is only valid when task_type is 2 or 3. When task_status is RUNNING, it indicates that the navigation to this site is in progress; when task_status is COMPLETED, it indicates that the site has been reached; when task_status is FAILED, it indicates that the navigation to this site has failed; when task_status is SUSPENDED, it indicates that the navigation to this site has been paused. | Yes |
| target_point | array[number] | The coordinate point to navigate to currently is an array containing three elements, representing the x, y, and r coordinates in the world coordinate system respectively. This field is only valid when task_type is 1. When task_status is RUNNING, it indicates that the navigation to this coordinate point is in progress; when task_status is COMPLETED, it indicates that the coordinate point has been reached; when task_status is FAILED, it indicates that the navigation to this coordinate point has failed; when task_status is SUSPENDED, it indicates that the navigation to this coordinate point has been paused. | Yes |
| finished_path | array[string] | Stations already passed on the current navigation path, an array of stations, this field is only valid when task_type is 3 or 4. All intermediate points already passed will be listed here | Yes |
| unfinished_path | array[string] | Stations on the current navigation path that have not yet been passed, represented as an array of stations, are only valid when task_type is 3 or 4. All intermediate points that have not yet been passed will be listed here. | Yes |
| roller | object | For details on roller-related status, see 1029 (changed to be obtained via the moveStatusInfo field in the Robot Push API) | Yes |
| jack | object | For details on jacking-related status, see 1027 (changed to be obtained via the moveStatusInfo field in the Robot Push API) | Yes |
| yaw | number | Yaw angle, unit: rad | Yes |
| roll | number | Roll angle, unit: rad | Yes |
| pitch | number | Pitch angle, unit: rad | Yes |
| rfids | array[number] | All scanned RFID tag IDs; if no RFID tags are scanned, it will be an empty array | Yes |
| hook | object | Hook-related status | Yes |
| pgvs | array[Object] | QR code recognition data, see data example in 1017 | Yes |
| peripheral_data | array[number] | User-defined data in peripherals | Yes |
| calib_status | object | Robot Calibration | Yes |
| driver_emc | boolean | true indicates that the motor driver has an emergency stop, and false indicates that the motor driver has not had an emergency stop | Yes |
| src_release | boolean | SRC Listening Mode | Yes |
| controller_humi | number | Controller humidity, unit % | Yes |
| controller_voltage | number | Controller voltage, unit V | Yes |
| manual_charge | boolean | Only indicates whether the robot is connected to the manual charger, does not guarantee whether the power is on, and cannot move when connected to the manual charger (only SRC-2000 is supported) | Yes |
| auto_charge | boolean | Only indicates whether the robot is connected to the automatic charging station, without guaranteeing whether the power is on (only supported by SRC-2000) | Yes |
| electric | boolean | true indicates the relay is on, false indicates the relay is off | Yes |
| ssid | string | SSID of the currently connected Wi-Fi (the robot needs to support Wi-Fi connection and be already connected; otherwise, it will be empty) | Yes |
| rssi | number | Signal strength of the currently connected Wi-Fi, 0-100 percentage (the robot needs to support Wi-Fi connection and be already connected; otherwise, it is 0) | Yes |
| ap_addr | string | MAC address of the currently connected AP | Yes |
| loc_method | number | 0 = Natural contour positioning<br>1 = Reflective column positioning<br>2 = QR code positioning<br>3 = Odometry mode<br>4 = 3D positioning<br>5 = Sky code positioning<br>6 = Feature positioning<br>7 = 3D feature positioning<br>8 = 3D KF positioning | Yes |
