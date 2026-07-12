# Rotation

> Source: https://seer-group.feishu.cn/wiki/ICNRwskl5ib1H4knZiicsFqUnzf (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Navigation API

## Request

- **API number**: 3056 (0x0BF0)
- **Name**: robot_task_turn_req
- **Description**: Rotation, rotate a fixed angle at a fixed angular speed
- **JSON data area**: See table below.

> Note:
> 3055(Translation), 3056(Rotation), 3057 cannot be performed simultaneously

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| angle | number | Rotation angle (robot coordinate system), absolute value, unit: rad, can be greater than 2π | NO |
| vw | number | Angular speed of rotation (robot coordinate system), positive for counterclockwise rotation, negative for clockwise rotation, unit: rad/s | NO |
| mode | number | 0 = mileage mode (Motion based on mileage), 1 = localization mode, default is mileage mode | YES |

The mileage mode does not require precise localization, but for a large rotation angle, a large error may occur, and the error increases as the rotation angle increases. The localization mode requires stable localization in the current environment, and the error is related to the current environment and localization accuracy.

### Request Example

```json
{"angle":3.14,"vw":1.6}
```

```
// rotate 3.14 rad with rotation speed 1.6rad/s
5A 01 00 01 00 00 00 17 0B F0 00 00 00 00 00 00
7B 22 61 6E 67 6C 65 22 3A 33 2E 31 34 2C 22 76
77 22 3A 31 2E 36 7D
```

## Response

- **API number**: 13056 (0x3300)
- **Name**: robot_task_turn_res
- **Description**: Response of rotation
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | error message | YES |

### Response Example

```json
{
  "ret_code": 0
}
```

```
5A 01 00 01 00 00 00 0E 33 00 0B F0 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
