# Clear Shelf Description File

> Source: https://seer-group.feishu.cn/wiki/BgWMwdAWWiI5Y8k4eF0cd16hn9g (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

## Request

- **API number**: 4356 (0x1104)
- **Name**: robot_config_clear_goodsshape_req
- **Description**: Clear shelf description file.
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 11 04 00 00 00 00 00 00
```

## Response

- **API number**: 14356 (0x3814)
- **Name**: robot_config_clear_goodsshape_res
- **Description**: Response of clear shelf description file
- **JSON data area**: See table below.

| Field name | Type | Description | Whether default |
|---|---|---|---|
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
5A 01 00 01 00 00 00 0E 38 14 11 04 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
