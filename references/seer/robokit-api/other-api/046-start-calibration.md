# Start Calibration

> Source: https://seer-group.feishu.cn/wiki/LPBPwCAYOiniFaky4p1cuoBnnrc (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

## Request

- **Code**: 6110
- **Name**: ROBOT_OTHER_CALIBRATE_REQ
- **Description**: Start calibration
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| calib_list | object array | List of equipment to be calibrated | No |

### Request Example

```json
{
    "calib_list":[
        {
            "calib_type":1, //calibration type
            "device_name":"laser1" //device name
        }
    ]
}
```

> Note 1: The calibration type needs to view the calibration type list, see: Query Robot Support Calibration List
> Note 2: The device name needs to be checked in the model file.

## Response

- **Code**: 16110
- **Name**: ROBOT_OTHER_CALIBRATE_RES
- **Description**: Response to start calibration
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| ret_code | number | API error code | Yes |
| create_on | string | API upload timestamp | Yes |
| err_msg | string | Error message | Yes |
