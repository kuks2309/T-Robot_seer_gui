# Query historical control right information

> Source: https://seer-group.feishu.cn/wiki/Fzlow9oKEi2JCAkfWfmcSJmPngc (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Number**: 1061 (0x0425)
- **Name**: robot_status_lock_history_req
- **Description**: Query historical control right information
- **JSON Data Area**: None

### Request Example

```
5A 01 00 00 00 00 00 00 04 25 04 25 00 00 00 00
```

## Response

- **Number**: 11061 (0x2B35)
- **Name**: robot_status_lock_history_res
- **Description**: Response for querying historical control right information
- **JSON Data Area**: See the table below

| Field Name | Type | Description | Defaultable |
|---|---|---|---|
| lock_history | json array | Historical Control Rights List | No |
| ret_code | number | API Error Code | Yes |
| create_on | string | API Upload Timestamp | Yes |
| err_msg | string | Error Message | Yes |

The lock_history field is as follows:

| Field Name | Type | Description | Defaultable |
|---|---|---|---|
| ip | string | IP of control ownership | No |
| port | number | Port for issuing a request to obtain control | No |
| type | number | Control type | No |
| nick_name | string | Control name | No |
| time_t | number | Time to acquire control | No |
| desc | string | Control authority description | No |
| time_t_unlock | number | Time of releasing control | No |

### Response Example

```json
{
    "create_on": "2025-09-28T18:05:30.890+0800",
    "lock_history": [
        {
            "desc": "",
            "ip": "192.168.12.173",
            "nick_name": "DESKTOP-80MB6O0",
            "port": 57426,
            "time_t": 1759053921,
            "time_t_unlock": 1759053928,
            "type": 2
        }
    ],
    "ret_code": 0
}
```
