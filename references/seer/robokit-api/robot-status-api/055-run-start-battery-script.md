# Run Start Battery Script

> Source: https://seer-group.feishu.cn/wiki/Jg27wNp2xiIdk9kaxGqcdU0enob (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Code**: 1901 (0x076D)
- **Name**: robot_status_startbatteryscript_req
- **Description**: Running external scripts
- **JSON data area**: None

### Request Example

```
5A 01 00 00 00 00 00 00 07 6D 07 6D 00 00 00 00
```

## Response

- **Code**: 11901 (0x2E7D)
- **Name**: robot_status_startbatteryscript_res
- **Description**: Response to running an external script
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
