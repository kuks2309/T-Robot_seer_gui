# Upload and Switch Map Files (unreleased 3.5)

> Source: https://seer-group.feishu.cn/wiki/QkBvwILo7imqW0kjJqDcbCMUn7b (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

## Request

- **Code**: 4488 (0x1188)
- **Name**: robot_config_upload_and_switch_map_req
- **Description**: Upload and switch map files
- **JSON area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| map_name | string | Uploaded map name | No |

- **Data area**: map data

### Request Example

```json
{
    "map_name": "1f"
}
```

## Response

- **Code**: 14488 (0x3898)
- **Name**: robot_config_upload_and_switch_map_res
- **Description**: Response for uploading and switching map files
- **JSON data area**: see table below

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
