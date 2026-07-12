# Query the blocked status of the robot

> Source: https://seer-group.feishu.cn/wiki/B3qdw6SDIiklNnkzuPRcX8BZnjg (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Number**: 1006 (0x03EE)
- **Name**: robot_status_block_req
- **Description**: Query the blocked status of the robot
- **JSON Data Area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 03 EE 00 00 00 00 00 00
```

## Response

- **Number**: 11006 (0x2AFE)
- **Name**: robot_status_block_res
- **Description**: Response for querying the blocked status of the robot
- **JSON Data Area**: See the table below

If the JSON object in the response data contains key-value pairs not mentioned in the API, they can be ignored and their meaning need not be considered. This note will not be repeated below.

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| blocked | boolean | Is the robot blocked? | Yes |
| block_reason | number | Reasons for being blocked, 0 = Ultrasonic, 1 = Laser, 2 = Fallingdown (fall prevention sensor), 3 = Collision (collision sensor), 4 = Infrared (infrared sensor), 5 = Lock (vehicle locking switch), 6 = Dynamic Obstacle, 7 = Virtual Laser Point, 8 = 3D Camera, 9 = Distance Sensor, 10 = DI Ultrasonic | Yes |
| block_x | number | X coordinate of the position of the nearest obstacle, unit: m | Yes |
| block_y | number | y-coordinate of the position of the nearest obstacle, unit: m | Yes |
| block_ultrasonic_id | number | The ultrasound ID number of the blockage, only meaningful when block_reason = 0. Deprecated in 3.2.8.0, replaced with block_id | Yes |
| block_di | number | The id number of the DI where blocking occurred, only meaningful when block_reason = 2, 3, 4. Deprecated in 3.2.8.0, replaced with block_id | Yes |
| block_id | number | The ID number of the block occurrence, only meaningful when block_reason = 0, 1, 2, 3, 4, 9, 10<br>New in 3.2.8.0 | Yes |
| slowed | boolean | Whether the robot decelerates | Yes |
| slow_reason | number | Reasons for deceleration, 0 = Ultrasonic, 1 = Laser, 2 = Fallingdown (fall prevention sensor), 3 = Collision (collision sensor), 4 = Infrared (infrared sensor), 5 = Lock (vehicle locking switch), 6 = Dynamic obstacle, 7 = Virtual laser point, 8 = 3D camera, 9 = Distance sensor, 10 = DI Ultrasonic | Yes |
| slow_x | number | The x-coordinate of the position of the nearest obstacle causing deceleration, unit: m | Yes |
| slow_y | number | The y-coordinate of the position of the nearest obstacle causing deceleration, unit: m | Yes |
| slow_ultrasonic_id | number | The ultrasonic ID number for deceleration, only meaningful when slow_reason = 0. Deprecated in 3.2.8.0, replaced with slow_id | Yes |
| slow_di | number | The id number of the DI where deceleration occurs, only meaningful when slow_reason = 2, 3, 4. Deprecated in 3.2.8.0, replaced with slow_id | Yes |
| slow_id | number | ID number of the occurrence of deceleration, only meaningful when slow_reason = 0, 1, 2, 3, 4, 9, 10<br>New in 3.2.8.0 | Yes |
| ret_code | number | API Error Code | Yes |
| create_on | string | API Upload Timestamp | Yes |
| err_msg | string | Error Message | Yes |

### Response Example

```json
{
  "block_x": 15.2845,
  "block_y": -8.1834,
  "blocked": false,
  "ret_code": 0,
  "slowed": false
}
```
