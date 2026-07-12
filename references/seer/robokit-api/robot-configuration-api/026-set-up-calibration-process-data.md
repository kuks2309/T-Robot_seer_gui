# Set up Calibration Process Data

> Source: https://seer-group.feishu.cn/wiki/DYUnw66Zyi5KWJkz3sscq4H9nYc (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

## Request

- **Code**: 4201
- **Name**: ROBOT_CONFIG_CALIB_PUSH_DATA_REQ
- **Description**: Set up calibration process data
- **JSON data area**: see table below

### Request Example

```json
{
  "data":"Fitting error during the process is 0.022724m per meter movement (in wheel movement meaning)"
}
```

> Note: The input data is for reference only.

## Response

- **Code**: 14201
- **Name**: ROBOT_CONFIG_CALIB_PUSH_DATA_RES
- **Description**: Set the response to the calibration process data
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| ret_code | number | API error code | Yes |
| create_on | string | API upload timestamp | Yes |
| err_msg | string | Error message | Yes |
