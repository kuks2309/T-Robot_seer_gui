# Set GNSS to Rover mode

> Source: https://seer-group.feishu.cn/wiki/FWadwsG0yicfJgkNKnRc0yntnue (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

## Request

- **API number**: 4462 (0x116e)
- **Name**: robot_config_set_gnss_rover_req
- **Description**: Set GNSS to Rover mode
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| id | string | GNSS id | YES |

### Request Example

```
// {"id":"g1"}
5A 01 00 00 00 00 00 0B 11 6C 11 6E 00 00 00 00
7B 22 69 64 22 3A 22 67 31 22 7D
```

## Response

- **API number**: 14462 (0x387e)
- **Name**: robot_config_set_gnss_rover_res
- **Description**: Response to set GNSS to Rover mode.
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| status | bool | Configuration status: Configuration failure =false<br>configuration succeeds =true | YES |
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

### Response Example

```json
{
        "create_on": "2022-01-07T14:10:39.629Z",
        "ret_code": 0,
        "status": false
}
```
