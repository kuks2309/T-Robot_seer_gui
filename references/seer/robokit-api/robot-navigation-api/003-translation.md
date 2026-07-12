# Translation

> Source: https://seer-group.feishu.cn/wiki/E4cuw1V7Niedv9kvMWHcm9VXnph (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Navigation API

## Request

- **API number**: 3055 (0x0BEF)
- **Name**: robot_task_translate_req
- **Description**: Translation; Move a fixed distance in a straight line at a fixed speed.
- **JSON data area**: See table below.

> Note:
> 1. 3055 (translation), 3056 (rotation), 3057, and 3058 cannot be performed simultaneously
> 2. If the current task is not completed, after issuing a new navigation task using this API, the current task will be cancelled and the newly issued task will be executed immediately.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| dist | number | Linear movement distance, absolute value, unit: m | NO |
| vx | number | The movement speed for X direction in the robot coordinate system, positive is forward, negative is backward, unit: m/s | YES |
| vy | number | The movement speed for Y direction in the robot coordinate system, positive is to the left, negative is to the right, unit: m/s | YES |
| mode | number | 0 = mileage mode (Motion based on mileage), 1 = localization mode, default is mileage mode | YES |

If vx and vy both have values, then will use composition of velocities.

Mileage mode does not require precise localization, but it may produce large errors for long-distance movements. The error increases with distance. The localization mode requires stable localization in the current environment, and the error is related to the current environment and localization accuracy.

### Request Example

```json
{"dist":5.0,"vx":0.5,"vy":0.5}
```

```
// move straight for 5m
5A 01 00 01 00 00 00 1E 0B EF 00 00 00 00 00 00
7B 22 64 69 73 74 22 3A 35 2E 30 2C 22 76 78 22
3A 30 2E 35 2C 22 76 79 22 3A 30 2E 35 7D
```

## Response

- **API number**: 13055 (0x32FF)
- **Name**: robot_task_translate_res
- **Description**: Response of translation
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
5A 01 00 01 00 00 00 0E 32 FF 0B EF 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
