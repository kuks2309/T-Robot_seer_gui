# Query Robot Roller Status

> Source: https://seer-group.feishu.cn/wiki/Iu6CwPAWjilvAxkVeYYcxzQznuh (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

> Only makes sense for robots equipped with rollers or belts.

## Request

- **API number**: 1029 (0x0405)
- **Name**: robot_status_roller_req
- **Description**: Robot roller status inquiry
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 04 05 00 00 00 00 00 00
```

## Response

- **API number**: 11029 (0x2B15)
- **Name**: robot_status_roller_res
- **Description**: Response of robot roller status inquiry
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| roller_mode | boolean | Operating mode, false = manual, true = automatic | YES |
| roller_state | number | Running status, 0x01 = standby, 0x02 = executing, 0x03 = executing completed, 0x04 = stop, 0xFF = executing failed | YES |
| roller_enable | boolean | Whether the roller is enabled, false = disabled, true = enabled | YES |
| roller_error_code | number | Roller error code | YES |
| roller_isFull | boolean | Whether the roller has goods, false = no goods, true = has goods | YES |
| roller_speed | number | Motor speed of roller | YES |
| roller_emc | boolean | Whether the roller in Estop, false = not Estop, true = Estop | YES |
| peripheral_data | array[number] | User-defined data in a peripheral | YES |
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

### roller_error_code Definition

```
0x00（00）,       // No error
0x11（17）,       // Motor error
0x01（01）,       // Roller has goods（Load）
0x02（02）,       // Roller is empty（Unload）
0x03（03）,       // Load timeout
0x04（04）,       // Unload timeout
0x05（05）,       // The goods are too long
```

### Response Example

```json
{
  "peripheral_data": [],
  "ret_code": 0,
  "roller_emc": false,
  "roller_enable": false,
  "roller_error_code": 0,
  "roller_isFull": false,
  "roller_mode": false,
  "roller_speed": 0,
  "roller_state": 0
}
```
