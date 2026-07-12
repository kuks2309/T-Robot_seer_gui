# Roller (belt) Left Unload

> Source: https://seer-group.feishu.cn/wiki/Rfocw3SVWiVgX7k9KlDcYAqPn9f (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

> Note: The command will return immediately, so you need to check whether the loading is completed by the roller_state in the 1029 or 1100 command. The unloading may fail due to timeout.

> Warning: Roller motion commands are not accepted during robot movement.

## Request

- **API number**: 6062 (0x17AE)
- **Name**: robot_other_roller_left_unload_req
- **Description**: Roller (belt) left unload
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 17 AE 00 00 00 00 00 00
```

## Response

- **API number**: 16062 (0x3EBE)
- **Name**: robot_other_roller_left_unload_res
- **Description**: Response of roller (belt) left unload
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
5A 01 00 01 00 00 00 0E 3E BE 17 AE 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
