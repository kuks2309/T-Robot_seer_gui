# Tray Rotation

> Source: https://seer-group.feishu.cn/wiki/ERf3wjTGNiyasMkxUv4cDTXLnYd (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Navigation API

## Request

- **API number**: 3057 (0x0BF1)
- **Name**: robot_task_spin_req
- **Description**: Tray rotation.
- **JSON data area**: See table below.

> Note:
> 1. 3055(Translation), 3056(Rotation), 3057 and 3058 cannot be performed simultaneously.
> 2. All angles of tray rotation are in "radians".
> 3. When the tray is not in spin mode, if the lifting platform is in the lowered state, the robot will automatically reset the tray angle to zero before navigating. If the lifting platform is in the lifting state, the robot will automatically reset the tray angle to zero or turn to 180 degrees before navigating. This feature can be turned off by setting the parameters AutoSpinToZeroInUnload (lifting state) and AutoSpinToZero (lowered state) to false.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| increase_spin_angle | number | Add an angle to the current tray angle. If the angle is positive, rotate counterclockwise, and if it is negative, rotate clockwise, unit: rad | YES |
| robot_spin_angle | number | Rotate the angle of the tray to an angle under the robot coordinate system. spin_direction is 0, then turn to the nearest; spin_direction is 1, then turn counterclockwise; spin_direction is -1, then turn clockwise, unit: rad | YES |
| global_spin_angle | number | Rotate the angle of the tray to an angle in the world coordinate system. spin_direction is 0, then turn to the nearest; spin_direction is 1, then turn counterclockwise; spin_direction is -1, then turn clockwise | YES |
| spin_direction | number | 0 = nearest, 1 = counterclockwise -1 = clockwise | YES |

### Request Example

```json
{"increase_spin_angle":1.57}
```

```
//  Rotate 1.57 radians counterclockwise
5A 01 00 01 00 00 00 00 0B F1 00 00 00 00 00 00
7B 22 69 6E 63 72 65 61 73 65 5F 73 70 69 6E 5F 61 6E 67 6C 65 22 3A 31 2E 35 37 7D
```

```json
{"robot_spin_angle":-1.57,"spin_direction":0.0}
```

```
//  Turn nearest to -1.57 radians (robot coordinate system)
5A 01 00 01 00 00 00 00 0B F1 00 00 00 00 00 00
7B 22 72 6F 62 6F 74 5F 73 70 69 6E 5F 61 6E 67 6C 65 22 3A 2D 31 2E 35 37 2C 22 73 70 69 6E 5F 64 69 72 65 63 74 69 6F 6E 22 3A 30 2E 30 7D
```

```json
{"global_spin_angle":-1.57,"spin_direction":0.0}
```

```
//  Turn nearest to -1.57 radians (world coordinate system)
5A 01 00 01 00 00 00 00 0B F1 00 00 00 00 00 00
7B 22 67 6C 6F 62 61 6C 5F 73 70 69 6E 5F 61 6E 67 6C 65 22 3A 2D 31 2E 35 37 2C 22 73 70 69 6E 5F 64 69 72 65 63 74 69 6F 6E 22 3A 30 2E 30 7D
```

## Response

- **API number**: 13057 (0x3301)
- **Name**: robot_task_spin_res
- **Description**: Response of tray rotation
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
5A 01 00 01 00 00 00 0E 33 01 0B F1 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
