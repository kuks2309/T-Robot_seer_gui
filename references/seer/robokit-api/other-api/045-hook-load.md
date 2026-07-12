# Hook Load

> Source: https://seer-group.feishu.cn/wiki/JAMtwPRJbiRDoOkibakcphZjnTh (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

> Note: Rear hook mechanism grips the carrier.

## Request

- **API number**: 6082 (0x17C2)
- **Name**: robot_other_hook_load_req
- **Description**: Hook load
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 17 C2 00 00 00 00 00 00
```

## Response

- **API number**: 16082 (0x3ED2)
- **Name**: robot_other_hook_load_res
- **Description**: Response of hook load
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
5A 01 00 01 00 00 00 0E 3E D2 17 C2 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
