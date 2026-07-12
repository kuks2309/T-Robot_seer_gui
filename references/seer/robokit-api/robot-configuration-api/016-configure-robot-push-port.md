# Configure Robot Push Port

> Source: https://seer-group.feishu.cn/wiki/Uu2nwdIg4iYXSukmGTKcD0bFnte (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

## Request

- **API number**: 4091 (0x0FFB)
- **Name**: robot_config_push_req
- **Description**: Configure robot push port 19301.
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| interval | integer | Message push interval (ms) | YES |
| included_fields | array[string] | Set the fields included in the message. | YES |
| excluded_fields | array[string] | Set excluded fields in messages. | YES |
| persistent | bool | Set whether the configuration is persisted (valid after a restart) | YES |

> Warning: include_fields and exclude_fields cannot be set at the same time

### Request Example

```json
// Set interval and include_fields at the same time.
{"interval":2000,"included_fields":["vx","vy"]}
```

```
5A 01 00 01 00 00 00 2F 0F FB 00 00 00 00 00 00
7B 22 69 6E 74 65 72 76 61 6C 22 3A 32 30 30 30
2C 22 69 6E 63 6C 75 64 65 64 5F 66 69 65 6C 64
73 22 3A 5B 22 76 78 22 2C 22 76 79 22 5D 7D
```

## Response

- **API number**: 14091 (0x370B)
- **Name**: robot_config_push_res
- **Description**: Response of configuring robot push port
- **JSON data area**: See table below

| Field name | Type | Description | Whether default |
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

```
5A 01 00 01 00 00 00 0E 37 0B 0F FB 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
