# Upload Application Parameter File (Unreleased)

> Source: https://seer-group.feishu.cn/wiki/NKTQwN0TqiDYOukltcJcXKSgnOf (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

## Request

- **Code**: 4481 (0x1181)
- **Name**: robot_config_upload_app_param_req
- **Description**: Upload application parameter files
- **JSON area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| path | string | Application parameter names should include parameter types and file names with suffixes, such as Localization/default.sloc | No |

- **Data area**: File content

### Request Example

```json
{
    "path": "Localization/default.sloc"
}
```

## Response

- **Code**: 14481 (0x3891)
- **Name**: robot_config_upload_app_param_res
- **Description**: Response for uploading application parameter files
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
