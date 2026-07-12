# Roller (belt) Back Load

> Source: https://seer-group.feishu.cn/wiki/UAN9wgVK2i8iVvkKV52ca2UZn1b (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

> Note: The command will return immediately, so you need to check whether the loading is completed by the roller_state in the 1029 or 1100 command. The loading may fail due to timeout.

> Warning: Roller motion commands are not accepted during robot movement.

## Request

- **API number**: 6058 (0x17AA)
- **Name**: robot_other_roller_back_load_req
- **Description**: Roller (belt) back load
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 17 AA 00 00 00 00 00 00
```

## Response

- **API number**: 16058 (0x3EBA)
- **Name**: robot_other_roller_back_load_res
- **Description**: Response to roller (belt) back load
- **JSON data area**: See table below.

| Field name | Type | Description | Whether default |
| --- | --- | --- | --- |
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
5A 01 00 01 00 00 00 0E 3E BA 17 AA 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
