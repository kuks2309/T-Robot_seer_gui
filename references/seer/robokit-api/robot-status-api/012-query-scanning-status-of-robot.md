# Query Scanning Status of Robot

> Source: https://seer-group.feishu.cn/wiki/GFaiw7SKUiqQY9kKqvNcxQVWnDd (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Code**: 1025 (0x0401)
- **Name**: robot_status_slam_req
- **Description**: Query the current scanning status of the robot.
- **JSON data area**: See table below.

| Field name | Type | Description | Can default |
|---|---|---|---|
| return_resultmap | boolean | Whether to return the built map. | Yes |

### Request Example

```
5A 01 00 01 00 00 00 00 04 01 00 00 00 00 00 00
```

## Response

- **Code**: 11025 (0x2B11)
- **Name**: robot_status_slam_res
- **Description**: Query the response of the robot's current scanning status.
- **JSON data area**: See table below.

| Field name | Type | Description | Can default |
|---|---|---|---|
| slam_status | number | 0 = no scanning, 1 = scanning (offline), 2 = scanning in real time (SLAM), 3 = scanning in 3D (offline), 4 = scanning in real time | Yes |
| ret_code | number | API error code | Yes |
| create_on | string | API upload timestamp | Yes |
| err_msg | string | Error message | Yes |
| resultmap | string | The constructed map, note: after stopping the mapping, data will not be returned immediately (data may be empty), please continue polling until non-empty data is returned, see the format: Smap Map Format File Parsing. | Yes |

### Response Example

```json
{
  "slam_status": 0
}
```
