# Delete Map Files (Unreleased 3.5)

> Source: https://seer-group.feishu.cn/wiki/IXWYwEBQxidkiXkDxBVc6DHVnoe (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

## Request

- **Code**: 4486 (0x1186)
- **Name**: robot_config_remove_map_req
- **Description**: Delete map files
- **JSON area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| path | string | Map name to be deleted | No |

- **Data area**: none

### Request Example

```json
{
    // Cannot delete the currently used map
    "path": "whole"
}
```

## Response

- **Code**: 14486 (0x3896)
- **Name**: robot_config_remove_map_res
- **Description**: Response to delete map files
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
