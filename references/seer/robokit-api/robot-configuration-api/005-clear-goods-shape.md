# Clear Goods Shape

> Source: https://seer-group.feishu.cn/wiki/BrSUwz1whikD3pkHofmcj3SbnGx (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

## Request

- **Code**: 4356 (0x1104)
- **Name**: robot_config_clear_goodsshape_req
- **Description**: Clear goods shape
- **JSON data area**: None

### Request Example

```
5A 01 00 00 00 00 00 23 11 04 00 00 00 00 00 00
```

## Response

- **Code**: 14356 (0x3814)
- **Name**: robot_config_clear_goodsshape_res
- **Description**: Clear goods shape response
- **JSON data area**: see below

| Field name | Type | Description | Can default |
|---|---|---|---|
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
5A 01 00 01 00 00 00 0E 38 14 11 05 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
