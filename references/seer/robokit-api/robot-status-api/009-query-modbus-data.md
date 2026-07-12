# Query Modbus Data

> Source: https://seer-group.feishu.cn/wiki/H7Umw5RoQihaiAkNN5Dc57Obn5c (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Code**: 1071 (0x042F)
- **Name**: ROBOT_STATUS_MODBUS_REQ
- **Description**: Query modbus data
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| 4x | json | The number of bits to be queried in JSON is temporarily only processed for writable registers (4x). | Yes |

### Request Example

```json
{"4x":[121,122]}
```

Or

```json
{"4x":["121","122"]}
```

## Response

- **Code**: 11071 (0x2B3F)
- **Name**: ROBOT_STATUS_MODBUS_REQ
- **Description**: Query modbus data
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| 4x | json | Queried register value | No |

### Response Example

```json
{"4x":{"121":1,"122":2}}
```
