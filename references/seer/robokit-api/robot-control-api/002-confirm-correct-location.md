# Confirm Correct Location

> Source: https://seer-group.feishu.cn/wiki/AJyHwNYUHi7POskMs9Sc1rtfnWh (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Control API

> Versions above 3.4.6.18 do not need to call the Confirm Location API again

## Request

- **Code**: 2003 (0x07D3)
- **Name**: robot_control_comfirmloc_req
- **Description**: Confirm correct positioning
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 07 D3 00 00 00 00 00 00
```

## Response

- **Code**: 12003 (0x2EE3)
- **Name**: robot_control_comfirmloc_res
- **Description**: Confirm the correct response for positioning
- **JSON data area**: see table below

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

### Response Example

```
5A 01 00 01 00 00 00 00 2E E3 00 00 00 00 00 00
```
