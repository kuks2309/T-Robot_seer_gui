# Clear Third-Party Warning

> Source: https://seer-group.feishu.cn/wiki/LMQrwTj5Eiuo4KkoiEDcryHunTg (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

> Note:
> Clear the Warning code of 54900.

## Request

- **API number**: 4803 (0x12C3)
- **Name**: robot_config_clearwarning_req
- **Description**: Clear third-party warning.
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 12 C3 00 00 00 00 00 00
```

## Response

- **API number**: 14803 (0x39D3)
- **Name**: robot_config_clearwarning_res
- **Description**: Response of clear third-party warning.
- **JSON data area**: See table below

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
5A 01 00 01 00 00 00 0E 39 D3 12 C3 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
