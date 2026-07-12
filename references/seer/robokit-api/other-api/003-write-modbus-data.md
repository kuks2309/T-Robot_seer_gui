# Write Modbus data

> Source: https://seer-group.feishu.cn/wiki/WtPxwENjqij050kXABDcssfvnMc (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

(3.4.6.14+)

## Request

- **Number**: 6086 (0x17C6)
- **Name**: ROBOT_OTHER_SET_MODBUS_REQ
- **Description**: Write Modbus data
- **JSON Data Area**: See the table below

| Field Name | Type | Description | Can be defaulted |
|---|---|---|---|
| 4x | json | Currently only processes writable register data, where the key in the json is the bit to be written, and the value is the written value, currently only bits 110-199 can be written | No |

### Request Example

```json
{
  "4x": {
  "120":1,
  "121":2
    }
}
```

## Response

- **Number**: 16086
- **Name**: ROBOT_OTHER_SET_MODBUS_RES
- **Description**: Response for writing Modbus data
- **JSON Data Area**: See the table below

| Field Name | Type | Description | Can be defaulted |
|---|---|---|---|
| ret_code | number | API Error Code | Yes |
| create_on | string | API Upload Timestamp | Yes |
| err_msg | string | Error Message | Yes |

### Response Example

```json
{
  "ret_code": 0
}
```

```
5A 01 00 01 00 00 00 0E 3E B1 17 A1 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
