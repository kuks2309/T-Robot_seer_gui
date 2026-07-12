# Load Map to Robot

> Source: https://seer-group.feishu.cn/wiki/EMO0w0fmqiVmfFkZ8jBcJWoFnng (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

## Request

- **API number**: 4010 (0x0FAA)
- **Name**: robot_config_uploadmap_req
- **Description**: Push map to robot.
- **JSON data area**: See it below.

The content in the data area is the entire json format map. For details, please refer to Smap Map Format File Parsing.

### Request Example

Omitted.

## Response

- **API number**: 14010 (0x36BA)
- **Name**: robot_config_uploadmap_res
- **Description**: Response of push map to robot
- **JSON data area**: See table below

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

### Response Example

Omitted.
