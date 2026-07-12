# Download Map Project (Unpublished)

> Source: https://seer-group.feishu.cn/wiki/LPHVwkRxriRgaIkKrFScMH52nkb (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Code**: 1912 (0x0778)
- **Name**: robot_status_download_map_req
- **Description**: Download map project
- **JSON area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| type | string | "all" = entire map project, "dir" = individual folder, "file" = individual file | No |
| path | string | Folder name or file path | Cannot be defaulted when type is dir or file |

- **Data area**: none

### Request Example

```json
// Download the entire map project as a ZIP
{
    "type": "all"
}
// Download a single folder
{
    "type": "dir",
    "path": "whole"
}
// Download a single file
{
    "type": "file",
    "path": "whole/0.smap"
}
```

## Response

- **Code**: 11912 (0x2E88)
- **Name**: robot_status_download_map_res
- **Description**: Download map project response
- **JSON data area**: see below

If no error occurs, the content in the data area is the file content

If an error occurs, the response example is as follows:

### Response Example

```json
{
    "create_on": "2021-11-10T15:45:30.077Z",
    "err_msg": "file not exist",
    "ret_code": 40055
}
```
