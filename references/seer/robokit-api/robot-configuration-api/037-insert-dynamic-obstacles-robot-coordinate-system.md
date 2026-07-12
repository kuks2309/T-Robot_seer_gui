# Insert Dynamic Obstacles (Robot Coordinate System)

> Source: https://seer-group.feishu.cn/wiki/HKn4w0ngQi9TMSkqD0OcYyhtnGb (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

## Request

- **API number**: 4350 (0x10FE)
- **Name**: robot_config_addobstacle_req
- **Description**: Add dynamic obstacles (robot coordinate system).
- **JSON data area**: See table below.

> Note: Add a rectangular dynamic obstacle in the robot coordinate system.

| Field name | Type | Description | Whether default |
|---|---|---|---|
| name | string | Obstacle name, unique | NO |
| x1 | double | The x coordinate of the first vertex of the rectangle (robot coordinate system), unit m | NO |
| y1 | double | The y coordinate of the first vertex of the rectangle (robot coordinate system), unit m | NO |
| x2 | double | The x coordinate of the second vertex of the rectangle (robot coordinate system), unit m | NO |
| y2 | double | The y coordinate of the second vertex of the rectangle (robot coordinate system), unit m | NO |
| x3 | double | The x coordinate of the third vertex of the rectangle (robot coordinate system), unit m | NO |
| y3 | double | The y coordinate of the third vertex of the rectangle (robot coordinate system), unit m | NO |
| x4 | double | The x coordinate of the fourth vertex of the rectangle (robot coordinate system), unit m | NO |
| y4 | double | The y coordinate of the fourth vertex of the rectangle (robot coordinate system), unit m | NO |

### Request Example

Example 1: Adding a single

```json
{"name":"obstacle2","x1":2.0,"y1":0.6,"x2":4.0,"y2":0.6,"x3":4.0,"y3":1.2,"x4":2.0,"y4":1.2}
```

```
// Add dynamic obstacle2 in robot coordinate system.
5A 01 00 01 00 00 00 5C 10 FE 00 00 00 00 00 00
7B 22 6E 61 6D 65 22 3A 22 6F 62 73 74 61 63 6C
65 32 22 2C 22 78 31 22 3A 32 2E 30 2C 22 79 31
22 3A 30 2E 36 2C 22 78 32 22 3A 34 2E 30 2C 22
79 32 22 3A 30 2E 36 2C 22 78 33 22 3A 34 2E 30
2C 22 79 33 22 3A 31 2E 32 2C 22 78 34 22 3A 32
2E 30 2C 22 79 34 22 3A 31 2E 32 7D
```

Example 2: Adding multiple

```json
[{"name":"obstacle2","x1":2.0,"y1":0.6,"x2":4.0,"y2":0.6,"x3":4.0,"y3":1.2,"x4":2.0,"y4":1.2}]
```

> Note: When the server receives the detailed coordinates of the dynamic obstacle, the obstacle with the name field data will be added to the corresponding coordinates of the robot coordinate system.
> As shown in the following figure:

> Note: An image on the original page could not be exported.

## Response

- **API number**: 14350 (0x380E)
- **Name**: robot_config_addobstacle_res
- **Description**: Response of add dynamic obstacles (robot coordinate system)
- **JSON data area**: See table below.

| Field name | Type | Description | Whether default |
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
5A 01 00 01 00 00 00 0E 38 0E 10 FE 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
