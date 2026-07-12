# Lifting Unload

> Source: https://seer-group.feishu.cn/wiki/Mjodwv6sriYgphkQrbpcDUhhn5g (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

> Note: This command will return immediately, so you need to query jack_state in the 1027 or 1100 command.

## Request

- **API number**: 6071 (0x17B7)
- **Name**: robot_other_jack_unload_req
- **Description**: Jack unload
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 17 B7 00 00 00 00 00 00
```

## Response

- **API number**: 16071 (0x3EC7)
- **Name**: robot_other_jack_unload_res
- **Description**: Response of jacking unload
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
5A 01 00 01 00 00 00 0E 3E C7 17 B7 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
