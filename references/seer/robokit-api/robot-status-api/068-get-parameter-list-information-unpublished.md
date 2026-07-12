# Get parameter list information (unpublished)

> Source: https://seer-group.feishu.cn/wiki/ObLawM7YZiA8PFkWmWncwTGenJg (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Number**: 1910 (0x0776)
- **Name**: robot_status_param_file_list_req
- **Description**: Get application parameter list information
- **JSON Data Area**:

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| type | string | Parameter type, device indicates getting the device list, app indicates getting the application list. | No |
| app_type | string | This field is valid when type is app.<br>Application type, when empty, returns list information containing all application types. | Yes |

### Request Example

```json
{
    "app_type": "Localization",
    "type": "app"
}
```

## Response

- **Number**: 11910 (0x2E86)
- **Name**: robot_status_param_file_list_res
- **Description**: Response for getting parameter list information
- **Data Area**: See Example

### Response Example

```json
{
        "list": [{
                "last_modified": "2024-11-12 13:22:04",
                "md5": "d64051347897952126ce9c4ab5ac9d2b",
                "relative_path": "localization/default.sloc",
                "size": 373,
                "type": "Localization"
        }]
}
```
