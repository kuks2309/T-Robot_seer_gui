# Set Driver Params

> Source: https://seer-group.feishu.cn/wiki/RzU8wwxvyi4VXIk8VAqcP60Mnxd (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

> Note: Refer to Query Driver Params to set params.

## Request

- **API number**: 4400 (0x1130)
- **Name**: robot_config_send_canframe_req
- **Description**: set driver params
- **JSON data area**: See table below

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| channel | uint32 | port to be used, 1 or 2 | YES |
| id | uint32 | canid of sending message, such as 0x601 | YES |
| dlc | uint32 | data length of sending message, normally 8 | YES |
| extend | bool | whether the message is extended, normally false | YES |
| data | string | message data area, such as "40 40 60 00 00 00 00 00", the value is a hexadecimal number separated by Spaces | YES |

### Request Example

## Response

- **API number**: 14400 (0x3840)
- **Name**: robot_config_send_canframe_res
- **Description**: response of setting driver params
- **JSON data area**: See table below

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

### Response Example
