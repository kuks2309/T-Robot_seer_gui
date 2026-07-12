# Update transparent data

> Source: https://seer-group.feishu.cn/wiki/XUhAwSWIai5Q3xkdEHjcIUZzn9d (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

## Request

- **API number**: 6900
- **Name**: robot_other_update_transparent_data_req
- **Description**: update transparent data
- **JSON data area**: See table below

### Request Example

```json
{
  "key": {...} // key is user-defined field, value is user-defined data content
}
```

## Response

- **API number**: 16900
- **Name**: robot_other_update_transparent_data_res
- **Description**: response of updating transparent data
- **JSON data area**: See table below

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

### Response Example

```json
{
  "ret_code": 0
}
```
