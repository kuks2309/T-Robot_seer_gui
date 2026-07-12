# Query robot speed

> Source: https://seer-group.feishu.cn/wiki/CGqbw9yZFiOVa6kSi8BcnYctnVb (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Number**: 1005 (0x03ED)
- **Name**: robot_status_speed_req
- **Description**: Query robot speed
- **JSON Data Area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 03 ED 00 00 00 00 00 00
```

## Response

- **Number**: 11005 (0x2AFD)
- **Name**: robot_status_speed_res
- **Description**: Response to querying robot speed
- **JSON Data Area**: See the table below

If there are Attribute–Value Pairs in the JSON Object of the response data area that are not mentioned in the API, they can be directly ignored without needing to concern about their meanings, and this will not be repeated below

| Field Name | Type | Description | Can be defaulted |
|---|---|---|---|
| vx | number | The actual velocity of the robot in the x-direction of the robot coordinate system, with the unit of m/s | Yes |
| vy | number | The actual velocity of the robot in the y-direction of the robot coordinate system, with the unit of m/s | Yes |
| w | number | The actual angular velocity of the robot in the robot coordinate system (i.e., clockwise rotation is negative, counterclockwise rotation is positive), unit: rad/s | Yes |
| steer | number | Current steering wheel angle of the single steering wheel robot, unit: rad | Yes |
| spin | number | Angle of the robot's tray (if any), unit: rad | Yes |
| r_vx | number | The speed received by the robot in the x-direction of the robot coordinate system, with the unit of m/s | Yes |
| r_vy | number | The velocity received by the robot in the y-direction of the robot coordinate system, with the unit of m/s | Yes |
| r_w | number | Angular velocity received by the robot in the robot coordinate system (i.e., clockwise rotation is negative, counterclockwise rotation is positive), unit: rad/s | Yes |
| r_steer | number | Steering wheel angle received by the single steering wheel robot, unit: rad | Yes |
| r_spin | number | The rotational speed of the received tray (if any) of the pallet robot, unit: rad/s | Yes |
| steer_angles | array[number] | The current steering angle of the multi-steering wheel robot, the angle order of the dual-steering wheels or multi-steering wheels is sorted according to the order in the model file, unit: rad | Yes |
| r_steer_angles | array[number] | Steering angles received by the multi-steering wheel robot, for dual steering wheels = [front steering wheel angle, rear steering wheel angle], unit: rad | Yes |
| is_stop | boolean | Is the robot chassis stationary (walking motor)? | Yes |
| ret_code | number | API Error Code | Yes |
| create_on | string | API Upload Timestamp | Yes |
| err_msg | string | Error Message | Yes |

### Response Example

```json
{
  "is_stop": true,
  "motor_steer_angles": [],
  "r_spin": 0,
  "r_steer": 0,
  "r_steer_angles": [
    0
  ],
  "r_vx": 0,
  "r_vy": 0,
  "r_w": 0,
  "ret_code": 0,
  "spin": 0,
  "steer": 0,
  "steer_angles": [
    0
  ],
  "vx": 0,
  "vy": 0,
  "w": 0
}
```
