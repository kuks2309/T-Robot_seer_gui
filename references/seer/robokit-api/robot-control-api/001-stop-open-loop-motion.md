# Stop open-loop motion

> Source: https://seer-group.feishu.cn/wiki/OldKwqjGRijFgjkwikHcUxmVnpg (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Control API

## Request

- **Number**: 2000 (0x07D0)
- **Name**: robot_control_stop_req
- **Description**: Stop open-loop motion
- **JSON Data Area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 07 D0 00 00 00 00 00 00
```

## Response

- **Number**: 12000 (0x2EE0)
- **Name**: robot_control_stop_res
- **Description**: Response to stop open-loop motion
- **JSON Data Area**: See the table below

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| ret_code | number | API Error Code | Yes |
| create_on | string | API Upload Timestamp | Yes |
| err_msg | string | Error message | Yes |

### Response Example

```
5A 01 00 01 00 00 00 0E 2E E0 07 D0 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
