# Pause Navigation

> Source: https://seer-group.feishu.cn/wiki/JBnawKTCgixRGfk4mdCc6ZA1nrd (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Navigation API

## Request

- **API number**: 3001 (0x0BB9)
- **Name**: robot_task_pause_req
- **Description**: Pause navigation
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 0B B9 00 00 00 00 00 00
```

## Response

- **API number**: 13001 (0x32C9)
- **Name**: robot_task_pause_res
- **Description**: Response of pause navigation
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
5A 01 00 01 00 00 00 0E 32 C9 0B B9 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
