# Clear Weight Sensor Value

> Source: https://seer-group.feishu.cn/wiki/UHS5wZYrjiqe5lkKClvccClCn7b (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Control API

## Request

- **Code**: 2026 (0x07EA)
- **Name**: robot_control_clear_weightdevvalue_req
- **Description**: clear weight sensor value

### Request Example

No

## Response

- **Code**: 12024 (0x2EFA)
- **Name**: robot_control_clear_weightdevvalue_res
- **Description**: Response of clearing weight sensor value
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| ret_code | number | API error code | No |
| create_on | string | API upload timestamp | No |
| err_msg | string | Error message | Yes |

### Response Example

```json
{
  "create_on": "2021-11-08T17:25:00.824Z",
  "ret_code": 0
}
```
