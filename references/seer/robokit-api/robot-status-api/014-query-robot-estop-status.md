# Query Robot Estop Status

> Source: https://seer-group.feishu.cn/wiki/PgNbwkLamiLSbtkjcjSc0IvHnMh (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **API number**: 1012 (0x03F4)
- **Name**: robot_status_emergency_req
- **Description**: Robot Estop status inquiry
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 03 F4 00 00 00 00 00 00
```

## Response

- **API number**: 11012 (0x2B04)
- **Name**: robot_status_emergency_res
- **Description**: Response of robot Estop status inquiry
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| emergency | boolean | True means the emergency stop button is activated (pressed), and false means the emergency stop button is inactive (unpressed). | YES |
| driver_emc | boolean | True means that the motor driver has an emergency stop, and false means that the motor driver has not emergency stop. | YES |
| electric | boolean | True indicates that the relay is on. False indicates that the relay is off. | YES |
| soft_emc | boolean | True indicates the motor driver has a soft emergency stop. False indicates the motor driver does not have a soft emergency stop. | YES |
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

### Response Example

```json
{
  "driver_emc": false,
  "electric": false,
  "emergency": false,
  "ret_code": 0,
  "soft_emc": false
}
```
