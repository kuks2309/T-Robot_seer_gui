# Query the status of the jacking mechanism

> Source: https://seer-group.feishu.cn/wiki/ZNJWwKPE7iuTp6kwIiWcYS0vnKo (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

> Only meaningful for robots with optional jacking mechanism

## Request

- **Number**: 1027 (0x0403)
- **Name**: robot_status_jack_req
- **Description**: Query the status of the jacking mechanism
- **JSON Data Area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 04 03 00 00 00 00 00 00
```

## Response

- **Number**: 11027 (0x2B13)
- **Name**: robot_status_jack_res
- **Description**: Response to query the status of the jacking mechanism
- **JSON Data Area**: See the table below

| Field Name | Type | Description | Defaultable |
|---|---|---|---|
| jack_mode | boolean | Operating mode, false = manual, true = automatic | Yes |
| jack_state | number | Operating status, 0x00 = Rising, 0x01 = Rising in place, 0x02 = Descending, 0x03 = Descending in place, 0x04 = Stopped, 0xFF = Execution failed | Yes |
| jack_enable | boolean | Whether jacking is enabled, false = not enabled, true = enabled | Yes |
| jack_error_code | number | Jacking Error Code | Yes |
| jack_isFull | boolean | Is there material on the jacking mechanism? false = no material, true = material present | Yes |
| jack_speed | number | Jacking mechanism motor speed, unit: mm/s | Yes |
| jack_emc | boolean | Whether the jacking mechanism has an emergency stop, false = no emergency stop, true = emergency stop | Yes |
| jack_height | number | Current jacking height, unit: m | Yes |
| peripheral_data | array[number] | User-defined data in peripherals | Yes |
| ret_code | number | API Error Code | Yes |
| create_on | string | API Upload Timestamp | Yes |
| err_msg | string | Error Message | Yes |

### Response Example

```json
{
  "jack_emc": false,
  "jack_enable": false,
  "jack_error_code": 0,
  "jack_height": 0,
  "jack_isFull": false,
  "jack_mode": false,
  "jack_speed": 0,
  "jack_state": 0,
  "peripheral_data": [],
  "ret_code": 0
}
```
