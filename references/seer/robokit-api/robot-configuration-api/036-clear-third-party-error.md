# Clear Third-Party Error

> Source: https://seer-group.feishu.cn/wiki/Uzbiwqo4FiLNT6kXoKwcT1yXnSe (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

> Note: Clear the error code of 52900.

## Request

- **API number**: 4801 (0x12C1)
- **Name**: robot_config_clearerror_req
- **Description**: Clear third-party error.
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 12 C1 00 00 00 00 00 00
```

## Response

- **API number**: 14801 (0x39D1)
- **Name**: robot_config_clearerror_res
- **Description**: Response of clear third party Error
- **JSON data area**: See table below.

| Field name | Type | Description | Whether default |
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
5A 01 00 01 00 00 00 0E 39 D1 12 C1 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
