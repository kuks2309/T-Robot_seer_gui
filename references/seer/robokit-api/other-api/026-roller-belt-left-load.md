# Roller (belt) Left Load

> Source: https://seer-group.feishu.cn/wiki/TSBLwzGQKimSoNkZBOdc5dlnn5e (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

> Note: The command will return immediately, and you need to use the roller_state in the 1029 or 1100 instruction to check whether the loading is complete. The left loading may fail due to timeout.

> Warning: The robot does not accept roller motion instructions during movement.

## Request

- **Code**: 6061 (0x17AD)
- **Name**: robot_other_roller_left_load_req
- **Description**: Roller (belt) left top material
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 17 AD 00 00 00 00 00 00
```

## Response

- **Code**: 16061 (0x3EBD)
- **Name**: robot_other_roller_left_load_res
- **Description**: Response of the material on the left side of the roller (belt)
- **JSON data area**: See table below.

| Field name | Type | Description | Can default |
|---|---|---|---|
| ret_code | number | API error code | Yes |
| create_on | string | API upload timestamp | Yes |
| err_msg | string | Error message | Yes |

### Response Example

```json
{
  "ret_code": 0
}
```

```
5A 01 00 01 00 00 00 0E 3E BD 17 AD 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
