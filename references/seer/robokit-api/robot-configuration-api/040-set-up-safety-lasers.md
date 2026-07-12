# Set up safety lasers

> Source: https://seer-group.feishu.cn/wiki/F8yBwbnboiCaubksdOdc4CFwnOe (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

## Request

- **Number**: 4451 (0x1163)
- **Name**: robot_config_set_safe_laser_req
- **Description**: Set safety laser
- **JSON Data Area**: See the table below

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| key | string | Key of Laser | No |
| enable | bool | Enable or not | No |

### Request Example

```json
{
    "key":"Laser-000",
    "enable":true
}
```

## Response

- **Number**: 14451 (0x3873)
- **Name**: robot_config_set_safe_laser_res
- **Description**: Set the response of the safety laser
- **JSON Data Area**: See below

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| ret_code | number | API Error Code | Yes |
| create_on | string | API Upload Timestamp | Yes |
| err_msg | string | Error Message | Yes |

### Response Example

```json
{
  "create_on": "2024-05-07T13:54:38.796+0800",
  "ret_code": 0
}
```
