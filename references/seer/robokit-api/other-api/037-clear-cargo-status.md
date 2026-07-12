# Clear Cargo Status

> Source: https://seer-group.feishu.cn/wiki/Npqgwxp3ziscftkRpIBcInf9nde (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

> Note: This API is used to clear cargo status

## Request

- **Code**: 6080 (0x17C0)
- **Name**: robot_other_reset_cargo_req
- **Description**: Clear Cargo Status
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 17 C0 00 00 00 00 00 00
```

## Response

- **Code**: 16080 (0x3ED0)
- **Name**: robot_other_reset_cargo_res
- **Description**: Clear Cargo Status Response
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
| --- | --- | --- | --- |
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
5A 01 00 01 00 00 00 0E 3E D0 17 C0 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
