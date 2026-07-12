# Stop Fork Motion

> Source: https://seer-group.feishu.cn/wiki/FEAMwDSZtiTxiRkwhJwc3sManWU (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

> Note: This API is used to stop fork motion.

## Request

- **API number**: 6041 (0x1799)
- **Name**: robot_other_stop_fork_req
- **Description**: Stop fork motion
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 17 99 00 00 00 00 00 00
```

## Response

- **API number**: 16041 (0x3EA9)
- **Name**: robot_other_stop_fork_res
- **Description**: Response of stopping fork motion
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

### Response Example

```json
{
  "ret_code": 0
}
```

```
5A 01 00 01 00 00 00 0E 3E A9 17 99 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
