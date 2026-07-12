# Get Script File List (3.5)

> Source: https://seer-group.feishu.cn/wiki/CNL7wuoXKiPl97kPKcic7juVnmh (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Code**: 1921 (0x0781)
- **Name**: robot_status_scripts_list_req
- **Description**: Get a list of script files
- **JSON area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| type | string | Script file type — "devices" for device scripts, "tasks" for task scripts. | No |

- **Data area**: none

### Request Example

```json
{
    "type": "devices"
}
```

## Response

- **Code**: 11921 (0x2E91)
- **Name**: robot_status_scripts_list_res
- **Description**: Get the response of the script file list
- **JSON data area**: see below

### Response Example

```json
{
        "create_on": "2024-12-18T09:44:26.410+0800",
        "list": [{
                "relative_path": "devices/a/a.py"
        }, {
                "relative_path": "devices/b/b.py"
        }],
        "ret_code": 0
}
```
