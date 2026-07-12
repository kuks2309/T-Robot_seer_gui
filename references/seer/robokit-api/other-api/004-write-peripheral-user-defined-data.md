# Write Peripheral User-defined Data

> Source: https://seer-group.feishu.cn/wiki/XDPvweUfSiWSXykIbrHcR1NknjL (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

## Request

- **Code**: 6049 (0x17A1)
- **Name**: robot_other_write_peripheral_data_req
- **Description**: Write peripheral user-defined data (for hook, jack, roller) three types of peripherals
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| id | uint32_t | ID number, 0~15 | No |
| data | uint16_t | Modbus register data | No |

### Request Example

Single write

```
5A 01 00 01 00 00 00 13 17 A1 00 00 00 00 00 00
```

```json
{"id":0,"data":233}
```

```
// After serialization, the hex is:
7B 22 69 64 22 3A 30 2C 22 64 61 74 61 22 3A 32 
33 33 7D
```

Multiple write

```json
{
  "peripheral_data": [{
    "id": 1,
    "data": 1
  },
  {
    "id": 2,
    "data": 2
  }]
}
```

## Response

- **Code**: 16049 (0x3EB1)
- **Name**: robot_other_write_peripheral_data_res
- **Description**: Response to write peripheral user-defined data
- **JSON data area**: see table below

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
5A 01 00 01 00 00 00 0E 3E B1 17 A1 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
