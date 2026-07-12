# Start Ambient Lamp Script

> Source: https://seer-group.feishu.cn/wiki/K0McwKbshi07Bzk7t5ycYfsInZc (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

Version: >3.4.5

## Request

- **Code**: 1903 (0x076F)
- **Name**: robot_status_startdmxscript_req
- **Description**: Running ambient lamp script
- **JSON data area**: None

### Request Example

```
5A 01 00 00 00 00 00 00 07 6F 07 6F 00 00 00 00
```

## Response

- **Code**: 11903 (0x2E7F)
- **Name**: robot_status_startdmxscript_res
- **Description**: Running ambient lamp script response
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| ret_code | number | API error code | Yes |
| create_on | string | API upload timestamp | Yes |
| err_msg | string | Error message | Yes |

### Response Example

```json
{
  "create_on": "2022-05-16T16:59:07.224Z",
  "ret_code": 0
}
```
