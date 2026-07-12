# Insert dynamic obstacle (world coordinate system)

> Source: https://seer-group.feishu.cn/wiki/EXsFwhGMpin7OEkiF7zcj3uRnFb (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

## Request

- **Number**: 4351 (0x10FF)
- **Name**: robot_config_addgobstacle_req
- **Description**: Insert dynamic obstacle (world coordinate system)
- **JSON Data Area**: See the table below

> Note: Insert a rectangular dynamic obstacle in the world coordinate system.

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| name | string | Obstacle name, must be unique | No |
| x1 | double | The x coordinate (world coordinate system) of the first vertex of the rectangle, unit: m | No |
| y1 | double | y-coordinate (world coordinate system) of the first vertex of the rectangle, unit: m | No |
| x2 | double | X coordinate of the second vertex of the rectangle (world coordinate system), unit: m | No |
| y2 | double | The y-coordinate (world coordinate system) of the second vertex of the rectangle, unit: m | No |
| x3 | double | x-coordinate (world coordinate system) of the third vertex of the rectangle, unit: m | No |
| y3 | double | y-coordinate (world coordinate system) of the third vertex of the rectangle, unit: m | No |
| x4 | double | x-coordinate (world coordinate system) of the fourth vertex of the rectangle, unit: m | No |
| y4 | double | y-coordinate (world coordinate system) of the fourth vertex of the rectangle, unit: m | No |

### Request Example

Example 1: Single Addition

```json
{"name":"obstacle1","x1":12.0,"y1":-3.6,"x2":14.0,"y2":-3.6,"x3":14.0,"y3":-4.4,"x4":12.0,"y4":-4.4}
```

```
// Add dynamic obstacle1 in global coordinate system.
5A 01 00 01 00 00 00 64 10 FF 00 00 00 00 00 00
7B 22 6E 61 6D 65 22 3A 22 6F 62 73 74 61 63 6C
65 31 22 2C 22 78 31 22 3A 31 32 2E 30 2C 22 79
31 22 3A 2D 33 2E 36 2C 22 78 32 22 3A 31 34 2E
30 2C 22 79 32 22 3A 2D 33 2E 36 2C 22 78 33 22
3A 31 34 2E 30 2C 22 79 33 22 3A 2D 34 2E 34 2C
22 78 34 22 3A 31 32 2E 30 2C 22 79 34 22 3A 2D
34 2E 34 7D
```

Example 2: Multiple Additions

```json
[{"name":"obstacle1","x1":12.0,"y1":-3.6,"x2":14.0,"y2":-3.6,"x3":14.0,"y3":-4.4,"x4":12.0,"y4":-4.4}]
```

> Note: When the server receives the detailed coordinates of a dynamic obstacle, it will add an obstacle with the field data of name at the corresponding coordinates in the world coordinate system.
> As shown in the figure below

> Note: An image on the original page could not be exported.

## Response

- **Number**: 14351 (0x380F)
- **Name**: robot_config_addgobstacle_res
- **Description**: Response to inserting a dynamic obstacle (world coordinate system)
- **JSON Data Area**: See the table below

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| ret_code | number | API Error Code | Yes |
| create_on | string | API Upload Timestamp | Yes |
| err_msg | string | Error Message | Yes |

### Response Example

```json
{
  "ret_code": 0
}
```

```
5A 01 00 01 00 00 00 0E 38 0F 10 FF 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
