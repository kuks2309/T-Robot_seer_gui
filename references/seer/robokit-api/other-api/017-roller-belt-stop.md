# Roller (belt) Stop

> Source: https://seer-group.feishu.cn/wiki/ECgGwc5IqiYu2Dkdfbac0AqMnSb (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

## Request

- **API number**: 6067 (0x17B3)
- **Name**: robot_other_roller_stop_req
- **Description**: Roller (belt) stop
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 17 B3 00 00 00 00 00 00
```

## Response

- **API number**: 16067 (0x3EC3)
- **Name**: robot_other_roller_stop_res
- **Description**: Response of roller stop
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
5A 01 00 01 00 00 00 0E 3E C3 17 B3 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
