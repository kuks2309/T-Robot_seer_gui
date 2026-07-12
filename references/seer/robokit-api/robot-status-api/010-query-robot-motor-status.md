# Query Robot Motor Status

> Source: https://seer-group.feishu.cn/wiki/DP4mwJi1wisFu6kJOGjceeP1nLd (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **API number**: 1040 (0x0410)
- **Name**: robot_status_motor_req
- **Description**: Robot motor status inquiry
- **JSON data area**: See table below.

| Field name | Type | Description | Whether Default |
|---|---|---|---|
| motor_names | array[string] | Get the specified motor status information according to the motor name.<br>If this field is defaulted (empty), it means to query all motor status information. | YES |

### Request Example

1. Get the status information of the motor named "motor1"

```
5A 01 00 01 00 00 00 1B 04 10 00 00 00 00 00 00
```

```
// {"motor_names": ["motor1"]}
5A 01 00 01 00 00 00 1B 04 10 00 00 00 00 00 00 7B 22 6D 6F 74 6F 72 5F 6E 61 6D 65 73 22 3A 20 5B 22 6D 6F 74 6F 72 31 22 5D 7D
```

2. Get all motor status information

```
5A 01 00 01 00 00 00 00 04 10 00 00 00 00 00 00
```

## Response

- **API number**: 11040 (0x2B20)
- **Name**: robot_status_motor_res
- **Description**: Response of robot motor status inquiry.
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| motor_name | string | Motor name | NO |
| type | number | Motor type<br>0=WALK<br>1=SPEED<br>2=SPIN<br>3=LINEAR<br>4=ROTATION<br>5=DO | YES |
| can_router | number | canPort corresponding to the model file | YES |
| can_id | number | canId corresponding to the model file | YES |
| position | number | Position, unit: (linear is m; steer, spin, rotation are rad) | YES |
| speed | number | Speed, unit: (linear is m/s; steer, spin, rotation are rad/s) | YES |
| current | number | Current (A) | YES |
| voltage | number | Voltage (V) | YES |
| stop | boolean | Stop or not | YES |
| error_code | number | Error code | YES |
| err | number | Error or not | YES |
| emc | boolean | Emergency stop or not | YES |
| temperature | number | Temperature | YES |
| encoder | number | Encoder | YES |
| passive | boolean | Whether it is a passive motor (refers to a motor that is not executed, only feedback) | YES |
| calib | boolean | Whether the calibration is completed | YES |
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

### Response Example

1. Response to "motor1" inquiry

```json
{
  "motor_info": [
    {
      "can_id": 2,
      "can_router": 2,
      "emc": false,
      "err": false,
      "error_code": 0,
      "motor_name": "motor1",
      "position": 0,
      "speed": 0,
      "stop": false
    }
  ],
  "ret_code": 0
}
```

2. All motor status data

```json
{
  "motor_info": [
    {
      "can_id": 1,
      "can_router": 1,
      "emc": false,
      "err": false,
      "error_code": 0,
      "motor_name": "motor",
      "position": 0,
      "speed": 0,
      "stop": false
    },
    {
      "can_id": 2,
      "can_router": 2,
      "emc": false,
      "err": false,
      "error_code": 0,
      "motor_name": "motor1",
      "position": 0,
      "speed": 0,
      "stop": false
    }
  ],
  "ret_code": 0
}
```
