# Set the Robot Push Port

> Source: https://seer-group.feishu.cn/wiki/SWqrwfORGiyJ3nkOoglcfu50ncZ (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Push API

## Request

- **API number**: 9300
- **Name**: robot_push_config_req
- **Description**: set the robot push port
- **JSON data area**: See table below

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| interval | Interger | interval of message sending(ms) | YES |
| included_fields | array[string] | set fields messages included | YES |
| excluded_fields | array[string] | set fields messages excluded | YES |

> Warning: include_fields and exclude_fields cannot be set simultaneously

### Request Example

```json
// 1）set interval to 2000 ms
{"interval":2000}

// 2）set include_fields
{"included_fields":["vx","vy"]}

// 3) set exclude_fields
{"exclude_fields":["blocked"]}

// 4) set interval and include_fields
{"interval":2000,"included_fields":["vx","vy"]}
```

## Response

- **API number**: 19300
- **Name**: robot_push_config_res
- **Description**: response of setting the robot push port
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
