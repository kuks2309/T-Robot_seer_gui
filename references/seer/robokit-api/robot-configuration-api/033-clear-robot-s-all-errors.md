# Clear Robot's All Errors

> Source: https://seer-group.feishu.cn/wiki/EYgnwXw5NiGpQikdyqgcLzTKnef (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

## Request

- **API number**: 4009 (0x0FA9)
- **Name**: robot_config_clearallerrors_req
- **Description**: Clear all current errors reported by the robot (only clear errors at the error level)
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 0F A9 00 00 00 00 00 00
```

Clears designated error codes.

```json
{"error_codes":[52000]}
```

## Response

- **API number**: 14009 (0x36B9)
- **Name**: robot_config_clearallerrors_res
- **Description**: Clear all current error responses from the robot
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
5A 01 00 01 00 00 00 0E 36 B9 0F A9 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
