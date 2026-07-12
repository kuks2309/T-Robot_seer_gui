# Get map list information (unpublished)

> Source: https://seer-group.feishu.cn/wiki/ElYMwYFriiqIhJkKshfctFhpndb (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Number**: 1911 (0x0777)
- **Name**: robot_status_map_list_req
- **Description**: Get map parameter list information
- **JSON Area**: None
- **Data Area**: None

### Request Example

None

## Response

- **Number**: 11911 (0x2E87)
- **Name**: robot_status_map_list_res
- **Description**: Response for getting map list information
- **Data Area**: See Example

### Response Example

```json
{
    "current_map": "0309-3F",
    "list": [
        {
            "last_modified": "2025-01-17 13:22:38",
            "md5": "a82eaf1983a83755f160587e297afff0",
            "relative_path": ".config",
            "size": 43
        },
        {
            "last_modified": "2025-03-27 18:40:41",
            "md5": "745319b32ae1eca21972b0d423f9de1c",
            "relative_path": "0307-3F/0.smap",
            "size": 13563
        },
        {
            "last_modified": "2025-03-28 09:04:37",
            "md5": "f24959a8a4e06ca3710b557b8b63e869",
            "relative_path": "0309-3F/0.smap",
            "size": 839496
        },
        {
            "last_modified": "2025-03-28 09:04:37",
            "md5": "fd97001d606ff2cc516bdca30bd330d2",
            "relative_path": "0309-3F/info.json",
            "size": 55939
        },
        {
            "last_modified": "2025-03-27 18:40:47",
            "md5": "4195c394b035b3b3382918bcc5cda74f",
            "relative_path": "0310-3F-2/0.smap",
            "size": 845569
        },
        {
            "last_modified": "2025-03-27 18:43:54",
            "md5": "4195c394b035b3b3382918bcc5cda74f",
            "relative_path": "0310-3F/0.smap",
            "size": 845569
        },
        {
            "last_modified": "2025-03-27 15:57:02",
            "md5": "e913edf7d4701f9bc9b4e497b4935667",
            "relative_path": "1/0.smap",
            "size": 15298
        },
        {
            "last_modified": "2025-03-27 15:57:02",
            "md5": "7dfb89ab2986550e5bff36214ae59ede",
            "relative_path": "1/info.json",
            "size": 115
        }
    ]
}
```
