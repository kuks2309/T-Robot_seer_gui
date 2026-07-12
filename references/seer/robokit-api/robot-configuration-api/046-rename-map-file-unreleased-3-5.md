# Rename Map File (Unreleased 3.5)

> Source: https://seer-group.feishu.cn/wiki/UKTTwO198iNddOkGimncOMJqnFc (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

## Request

- **Code**: 4487 (0x1187)
- **Name**: robot_config_rename_map_req
- **Description**: Rename map files
- **JSON area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| from | string | Map name to be renamed | No |
| to | string | New map name | No |

- **Data area**: none

### Request Example

```json
{
    "from": "1f",
    "to": "2f"
}
```

## Response

- **Code**: 14487 (0x3897)
- **Name**: robot_config_rename_map_res
- **Description**: Response to renaming map files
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
