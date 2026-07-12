# Clear Calibration Data according to Calibration Type

> Source: https://seer-group.feishu.cn/wiki/JUjiwZqHliGpJMkzX2gcq3jGnff (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

## Request

- **Code**: 4203
- **Name**: ROBOT_CONFIG_CALIB_CLEAR_REQ
- **Description**: Clear calibration data according to calibration type.
- **JSON data area**: See table below.

### Request Example

```json
[
    {
        "calib_type":1, //Calibration type
        "device_name":"laser1" //Device name
    },
    {
        "calib_type":3, //Calibration type
        "device_name":"locCamera" //Device name
    }
]
```

> Note 1: The calibration type needs to view the calibration type list, refer to Query Robot Support Calibration List.
> Note 2: The device name needs to be checked in the model file.

## Response

- **Code**: 14203
- **Name**: ROBOT_CONFIG_CALIB_CLEAR_RES
- **Description**: Response to clear calibration data based on calibration type
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| ret_code | number | API error code | Yes |
| create_on | string | API upload timestamp | Yes |
| err_msg | string | Error message | Yes |
