# Delete Application Parameter File (Unreleased)

> Source: https://seer-group.feishu.cn/wiki/OfHRwLbo2iDgbDkL7OPcGBqEnMd (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

## Request

- **Code**: 4480 (0x1180)
- **Name**: robot_config_remove_app_param_req
- **Description**: Delete application parameter files
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| path | string | Application parameter names should include parameter types and file names with suffixes, such as Localization/default.sloc | No |

### Request Example

No

## Response

- **Code**: 14480 (0x3890)
- **Name**: robot_config_remove_app_param_res
- **Description**: Delete the response of the application parameter file
- **JSON data area**: see below

| Field name | Type | Description | Can default |
|---|---|---|---|
| ret_code | number | API error code | Yes |
| create_on | string | API upload timestamp | Yes |
| err_msg | string | Error message | Yes |

### Response Example

```json
{
  "create_on": "2024-05-07T13:54:38.796+0800",
  "ret_code": 0
}
```
