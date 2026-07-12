# Query Batch Data 3

> Source: https://seer-group.feishu.cn/wiki/ILt4wJUDeiELKOk6PceczH2xn3d (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **API number**: 1102 (0x044E)
- **Name**: robot_status_all3_req
- **Description**: Batch data inquiry 3
- **JSON data area**: None

all3 is to get infrequently updated status data in one request, including 1002, 1007, 1021, 1022, 1025

### Request Example

```
//Return all data.
5A 01 00 01 00 00 00 00 04 4E 00 00 00 00 00 00
```

## Response

- **API number**: 11102 (0x2B5E)
- **Name**: robot_status_all3_res
- **Description**: Response of batch data inquiry 3
- **JSON data area**: See table below.

If there is a key-value in the JSON Object which is not mentioned in the API response data area, you can ignore it directly, which also applies to the following content.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| odo | number | Accumulated mileage, unit: m | YES |
| today_odo | number | Today's cumulative mileage, unit: m | YES |
| time | number | The current running time (the time from boot to now), unit: ms | YES |
| total_time | number | Cumulative running time, unit: ms | YES |
| controller_temp | number | Controller temperature, unit: ℃ | YES |
| controller_humi | number | Controller humidity, unit: % | YES |
| controller_voltage | number | Controller voltage, unit: V | YES |
| battery_level | number | Robot battery level, range [0, 1] | YES |
| battery_temp | number | Robot battery temperature, unit: ℃ | YES |
| charging | boolean | Whether the battery is charging | YES |
| voltage | number | Voltage, unit: V | YES |
| current | number | Current, Unit: A | YES |
| max_charge_voltage | number | The maximum voltage allowed to charge (-1 = the battery does not support this function), unit: V | YES |
| max_charge_current | number | Maximum current allowed to charge (-1 = the battery does not support this function), unit: A | YES |
| manual_charge | boolean | It only indicates whether the robot is connected to a manual charger, cannot ensure whether the charger power is turned on, and the robot cannot move when the manual charger is connected (only supported by SRC 2000) | YES |
| auto_charge | boolean | It only indicates whether the robot is connected to the automatic charging pile, and cannot ensure whether the charger power is turned on (only supported by SRC 2000) | YES |
| battery_cycle | number | Number of battery cycles (obtained from battery BMS, not guaranteed to be correct) | YES |
| reloc_status | number | 0 = FAILED(Localization failed), 1 = SUCCESS(Localization is correct), 2 = RELOCING(Relocating), 3 = COMPLETED(Localization completed) | YES |
| loadmap_status | number | 0 = FAILED(Failed to load map), 1 = SUCCESS(Map loading succeeded), 2 = LOADING(Loading map) | YES |
| slam_status | number | 0 = None, 1 = Scanning(Offline), 2 = Real-time scanning(SLAM) | YES |
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

### Response Example

```json
{
  "auto_charge": false,
  "battery_cycle": 0,
  "battery_level": 0,
  "battery_temp": 0,
  "calib_status": {
    "desc": "No calibration task",
    "status": 0
  },
  "charging": false,
  "controller_humi": 0,
  "controller_temp": 0,
  "controller_voltage": 0,
  "current": 0,
  "loadmap_status": 1,
  "manual_charge": false,
  "max_charge_current": 0,
  "max_charge_voltage": 0,
  "odo": 135191.236,
  "reloc_status": 1,
  "ret_code": 0,
  "slam_status": 0,
  "time": 948965592,
  "today_odo": 6365.95,
  "total_time": 2004939186,
  "voltage": 0
}
```
