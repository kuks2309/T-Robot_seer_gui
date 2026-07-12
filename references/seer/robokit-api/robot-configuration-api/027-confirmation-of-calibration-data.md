# Confirmation of Calibration Data

> Source: https://seer-group.feishu.cn/wiki/Ckr3wu1XGizVdjkQU52cEUrYnte (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

## Request

- **Code**: 4202
- **Name**: ROBOT_CONFIG_CALIB_CONFIRM_REQ
- **Description**: Confirm calibration data
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| valid | bool | True: valid, update cp file<br>false: invalid, discard | No |

### Request Example

```json
{
    "valid":true
}
```

## Response

- **Code**: 14202
- **Name**: ROBOT_CONFIG_CALIB_CONFIRM_RES
- **Description**: Response to confirm calibration data
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| ret_code | number | API error code | Yes |
| create_on | string | API upload timestamp | Yes |
| err_msg | string | Error message | Yes |
