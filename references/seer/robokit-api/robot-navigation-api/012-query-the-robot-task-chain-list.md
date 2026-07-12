# Query the Robot Task Chain List

> Source: https://seer-group.feishu.cn/wiki/G6hxw7QRui4kgkkabgycCoe1nHg (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Navigation API

## Request

- **Code**: 3115 (0x0C2B)
- **Name**: robot_tasklist_list_req
- **Description**: Query all task chains of the robot
- **JSON data area**: None

### Request Example

No

## Response

- **Code**: 13115 (0x333B)
- **Name**: robot_tasklist_list_res
- **Description**: Query the response of all task chains of the robot
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| tasklists | string array | Task chain list | Yes |
| ret_code | number | API error code | Yes |
| create_on | string | API upload timestamp | Yes |
| err_msg | string | Error message | Yes |

### Response Example

```json
{
  "create_on": "2022-11-24T17:57:37.153Z",
  "ret_code": 0,
  "tasklists": ["21-01-04-B-08-01-01", "task_20210720020304790"]
}
```
