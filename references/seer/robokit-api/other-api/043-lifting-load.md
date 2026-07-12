# Lifting Load

> Source: https://seer-group.feishu.cn/wiki/DTZsw3ePGiLTtNkl5sMcafVCntd (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

> Note: This command will return immediately, so you need to query jack_state in the 1027 or 1100 command.

## Request

- **API number**: 6070 (0x17B6)
- **Name**: robot_other_jack_load_req
- **Description**: Jacking load
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 17 B6 00 00 00 00 00 00
```

## Response

- **API number**: 16070 (0x3EC6)
- **Name**: robot_other_jack_load_res
- **Description**: Response of jacking load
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
5A 01 00 01 00 00 00 0E 3E C6 17 B6 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
