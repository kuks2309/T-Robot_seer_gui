# Stop Robot Battery Script

> Source: https://seer-group.feishu.cn/wiki/IBaRwUCrYiKt4KkFYzxcFAn4nse (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Code**: 1902 (0x076E)
- **Name**: robot_status_stopbatteryscript_req
- **Description**: Stop battery script
- **JSON data area**: None

### Request Example

```
5A 01 00 00 00 00 00 00 07 6E 07 6E 00 00 00 00
```

## Response

- **Code**: 11902 (0x2E7E)
- **Name**: robot_status_stopbatteryscript_res
- **Description**: Stop responding to battery scripts
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| ret_code | number | API error code | Yes |
| create_on | string | API upload timestamp | Yes |
| err_msg | string | Error message | Yes |

### Response Example

```json
{
  "create_on": "2022-05-16T17:02:58.472Z",
  "ret_code": 0
}
```
