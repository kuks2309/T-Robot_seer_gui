# Cancel Calibration

> Source: https://seer-group.feishu.cn/wiki/QXG4wPlFwid4eXkaxYqcNSfDnlA (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

## Request

- **Code**: 6111
- **Name**: ROBOT_OTHER_ENDCALIBRATE_REQ
- **Description**: Cancel calibration
- **JSON data area**: None

### Request Example

No

## Response

- **Code**: 16111
- **Name**: ROBOT_OTHER_ENDCALIBRATE_RES
- **Description**: Response to uncalibration
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| ret_code | number | API error code | Yes |
| create_on | string | API upload timestamp | Yes |
| err_msg | string | Error message | Yes |
