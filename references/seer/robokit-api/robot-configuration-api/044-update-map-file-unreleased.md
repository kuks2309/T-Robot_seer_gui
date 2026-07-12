# Update Map File (Unreleased)

> Source: https://seer-group.feishu.cn/wiki/EUcowpDUBiyVEak7JUFc0L44nKh (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

## Request

- **Code**: 4485 (0x1185)
- **Name**: robot_config_update_map_req
- **Description**: Upload map files
- **JSON area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| type | string | "All" = Upload the entire map project, "upload_dir" = Upload a single map, "file" = Upload a single file for a single map, "set_current" = Switch the current map | No |
| path | string | When type is upload_dir or file or set_current, it indicates the path of the folder or file to be operated on | Yes |

- **Data area**: File content

### Request Example

```json
{
    // When switching the entire map project, it will automatically switch to the map that comes first in dictionary order.
    "type": "all"
}
```

```json
{
    // When the map exists, the old map folder will be deleted and the new one will be used
    "type": "upload_dir",
    "path": "1F"
}
```

```json
{
    "type": "file",
    "path": "1F/0.smap"
}
```

## Response

- **Code**: 14485 (0x3895)
- **Name**: robot_config_update_map_res
- **Description**: Response to update map file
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
