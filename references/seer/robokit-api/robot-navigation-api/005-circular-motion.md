# Circular Motion

> Source: https://seer-group.feishu.cn/wiki/Ws6dwWNbDiYDxqkeHWYcjNwMnTe (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Navigation API

## Request

- **API number**: 3058 (0x0BF2)
- **Name**: robot_task_circular_req
- **Description**: Circular motion
- **JSON data area**: See table below.

> Note:
> 3055 (translation), 3056 (rotation), 3057 (spin), 3058 cannot be performed simultaneously.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| rot_radius | number | Rotation radius, unit m; the center of the rotation circle located on the left side of the robot coordinate system is positive, and the right side is negative. | YES |
| rot_degree | number | Rotation angle, unit ° | YES |
| rot_speed | number | Rotation speed, the unit is rad/s, negative number means clockwise. | YES |
| mode | number | 0 = mileage mode (move according to mileage), 1 = positioning mode, the default is the mileage mode. | YES |

### Request Example

```json
{"rot_radius":1,"rot_degree":360,"rot_speed":0.5, "mode":0}
```

```
// Rotate 360 degrees with a rotation radius of 1m, 0.5 rad/s
5A 01 00 01 00 00 00 00 0B F1 00 00 00 00 00 00
7B 22 72 6F 74 5F 72 61 64 69 75 73 22 3A 31 2C 22 72 6F 74 5F 64 65 67 72 65 65 22 3A 33 36 30 2C 22 72 6F 74 5F 73 70 65 65 64 22 3A 30 2E 35 2C 20 22 6D 6F 64 65 22 3A 30 7D
```

## Response

- **API number**: 13058 (0x3302)
- **Name**: robot_task_circular_res
- **Description**: Response of circular motion
- **JSON data area**: See table below

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

### Response Example

```json
{
  "ret_code": 0
}
```

```
5A 01 00 01 00 00 00 0E 33 02 0B F2 00 00 00 00
// {"ret_code":0}
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
