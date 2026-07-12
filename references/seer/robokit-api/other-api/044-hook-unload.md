# Hook Unload

> Source: https://seer-group.feishu.cn/wiki/QSHpwSFdiih66kk7ML8cnWgqnZc (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

> Note: Rear hook mechanism releases the carrier.

## Request

- **API number**: 6083 (0x17C3)
- **Name**: robot_other_hook_unload_req
- **Description**: Hook unload
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 17 C3 00 00 00 00 00 00
```

## Response

- **API number**: 16083 (0x3ED3)
- **Name**: robot_other_hook_unload_res
- **Description**: Response of hook unload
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
5A 01 00 01 00 00 00 0E 3E D3 17 C3 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
