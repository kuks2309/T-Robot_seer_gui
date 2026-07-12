# Lifting Stop

> Source: https://seer-group.feishu.cn/wiki/JKL0wzGetinwFfk8oFRc330jnWe (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

> Note: This command will return immediately, so you need to query jack_state in the 1027 or 1100 command.

## Request

- **API number**: 6072 (0x17B8)
- **Name**: robot_other_jack_stop_req
- **Description**: Jacking stop
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 17 B8 00 00 00 00 00 00
```

## Response

- **API number**: 16072 (0x3EC8)
- **Name**: robot_other_jack_stop_res
- **Description**: Response of jacking stop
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
5A 01 00 01 00 00 00 0E 3E C8 17 B8 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
