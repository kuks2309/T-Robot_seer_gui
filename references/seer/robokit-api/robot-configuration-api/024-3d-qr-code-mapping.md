# 3D QR Code Mapping

> Source: https://seer-group.feishu.cn/wiki/QTuAwNSdui1xkCksBfzc1BJznUd (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

Under development > 3.4.3

## Request

- **Code**: 4353 (0x1101)
- **Name**: robot_config_3dtagmapping_req
- **Description**: 3D QR code mapping
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| start | bool | True = enable mapping, false = disable mapping | No |

### Request Example

```json
{"start":true}
```

## Response

- **Code**: 14353 (0x3811)
- **Name**: robot_config_3dtagmapping_res
- **Description**: 3D QR code mapping response
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| ret_code | number | API error code | Yes |
| create_on | string | API upload timestamp | Yes |
| err_msg | string | Error message | Yes |

### Response Example

```json
{
  "ret_code": 0
}
```
