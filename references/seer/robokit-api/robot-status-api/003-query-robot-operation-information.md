# Query robot operation information

> Source: https://seer-group.feishu.cn/wiki/RGi3wSRmOiBridklk0LcbC13nog (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Number**: 1002 (0x03EA)
- **Name**: robot_status_run_req
- **Description**: Query the operating status information of the robot (such as running time, mileage, etc.)
- **JSON Data Area**: None

### Request Example

Data area length is 0, only contains the packet header:

```
5A 01 00 01 00 00 00 00 03 EA 00 00 00 00 00 00
```

## Response

- **Number**: 11002 (0x2AFA)
- **Name**: robot_status_run_res
- **Description**: Response to querying the operating status information of the robot
- **JSON Data Area**: See the table below

If the JSON object in the response data contains key-value pairs not mentioned in the API, they can be ignored and their meaning does not need to be considered. This will not be repeated below.

| Field Name | Type | Description | Can be defaulted |
|---|---|---|---|
| odo | number | Cumulative driving mileage, unit: m | Yes |
| today_odo | number | Today's cumulative driving mileage, unit: m | Yes |
| time | number | This running time (from power-on to the current time), unit: ms | Yes |
| total_time | number | Cumulative running time, unit: ms | Yes |
| controller_temp | number | Controller temperature, Unit: ℃ | Yes |
| controller_humi | number | Controller humidity, unit % | Yes |
| controller_voltage | number | Controller voltage, unit V | Yes |
| ret_code | number | API error code | Yes |
| create_on | string | API upload timestamp | Yes |
| err_msg | string | Error message | Yes |

### Response Example

```json
{
  "controller_humi": 50,
  "controller_temp": 30,
  "controller_voltage": 24,
  "odo": 146.34,
  "time": 794297,
  "total_time": 116606929
}
```
