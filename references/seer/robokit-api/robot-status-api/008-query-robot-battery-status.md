# Query Robot Battery Status

> Source: https://seer-group.feishu.cn/wiki/VVlmwVPzviY2f8kyzT9cUF8Hn3g (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **API number**: 1007 (0x03EF)
- **Name**: robot_status_battery_req
- **Description**: Robot battery status inquiry
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| simple | boolean | Whether to response only simple data, true = yes, false = no, and default is no. | YES |

### Request Example

```
5A 01 00 01 00 00 00 00 03 EF 00 00 00 00 00 00
```

```
// Response only simple data.
// {"simple":true}
5A 01 00 01 00 00 00 0F 03 EF 00 00 00 00 00 00
7B 22 73 69 6D 70 6C 65 22 3A 74 72 75 65 7D
```

## Response

- **API number**: 11007 (0x2AFF)
- **Name**: robot_status_battery_res
- **Description**: Response of robot battery status inquiry
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| battery_level | number | Robot battery level, range [0, 1] | YES |
| battery_temp | number | Robot battery temperature, unit: ℃ | YES |
| charging | boolean | Whether the battery is charging. | YES |
| voltage | number | Voltage, unit: V | YES |
| current | number | Current, Unit: A | YES |
| max_charge_voltage | number | The maximum voltage allowed to charge (-1 = the battery does not support this function), unit: V | YES |
| max_charge_current | number | Maximum current allowed to charge (-1 = the battery does not support this function), unit: A | YES |
| manual_charge | boolean | It only indicates whether the robot is connected to a manual charger, cannot ensure whether the charger power is turned on, and robot cannot move when the manual charger is connected (only supported by SRC-2000) | YES |
| auto_charge | boolean | It only indicates whether the robot is connected to the automatic charging pile, and cannot ensure whether the charger power is turned on (only supported by SRC-2000) | YES |
| battery_cycle | number | Number of battery cycles (obtained from battery BMS, not guaranteed to be correct) | YES |
| battery_user_data | string | Battery user-defined data | YES |
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

### Response Example

```json
{
  "auto_charge": false,
  "battery_cycle": 9,
  "battery_level": 0.87,
  "battery_temp": 35,
  "battery_user_data": "",
  "charging": false,
  "current": 2,
  "manual_charge": false,
  "max_charge_current": 5,
  "max_charge_voltage": 48,
  "ret_code": 0,
  "voltage": 24.5
}
```

If only simple data is responded (the data area only has battery level), the result is as follows:

```json
{"battery_level":0.8}
```
