# Switch map files (unreleased 3.5)

> Source: https://seer-group.feishu.cn/wiki/VQ0Bw2lfaiYYW2kMTXrcyXWZn0g (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

## Request

- **Code**: 4489 (0x1189)
- **Name**: robot_config_switch_map_req
- **Description**: Switch map files
- **JSON area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| map_name | string | Uploaded map name | No |

- **Data area**: none

### Request Example

```json
{
    "map_name": "1f"
}
```

## Response

- **Code**: 14489 (0x3899)
- **Name**: robot_config_switch_map_res
- **Description**: Response to switch map files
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
