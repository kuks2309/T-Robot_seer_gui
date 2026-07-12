# Roller (belt) Back Unload

> Source: https://seer-group.feishu.cn/wiki/FkAbwYSh9i6p7ekAobXcuODzndf (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

> Note: The command will return immediately, so you need to check whether the loading is completed by the roller_state in the 1029 or 1100 command. The back unloading may fail due to timeout.

> Warning: Roller motion commands are not accepted during robot movement.

## Request

- **API number**: 6059 (0x17AB)
- **Name**: robot_other_roller_back_unload_req
- **Description**: Roller (belt) back unload
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 17 AB 00 00 00 00 00 00
```

## Response

- **API number**: 16059 (0x3EBB)
- **Name**: robot_other_roller_back_unload_res
- **Description**: Response of roller (belt) back unload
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
5A 01 00 01 00 00 00 0E 3E BB 17 AB 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
