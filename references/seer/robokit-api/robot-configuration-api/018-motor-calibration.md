# Motor Calibration

> Source: https://seer-group.feishu.cn/wiki/Ir6aw9JvOiRP5gky39acBd5PnQe (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

## Request

- **API number**: 4150 (0x1036)
- **Name**: robot_config_motor_calib_req
- **Description**: Motor Calibration
- **JSON data area**: See table below.

> Warning:
> Currently this command support spin motors only.

| Field name | Type | Description | Whether Default |
|---|---|---|---|
| motor_name | string | Motor name (in robot model) | NO |

### Request Example

```json
{"motor_name":"motor1"}
```

```
// motor1
5A 01 00 01 00 00 00 17 10 36 00 00 00 00 00 00
7B 22 6D 6F 74 6F 72 5F 6E 61 6D 65 22 3A 22 6D 
6F 74 6F 72 31 22 7D
```

## Response

- **API number**: 14150 (0x36E2)
- **Name**: robot_config_motor_calib_res
- **Description**: Response of motor calibration
- **JSON data area**: See table below.

| Field name | Type | Description | Whether Default |
|---|---|---|---|
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

### Response Example

```json
{
  "ret_code": 0
}
```

```
5A 01 00 01 00 00 00 0E 37 46 10 36 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
