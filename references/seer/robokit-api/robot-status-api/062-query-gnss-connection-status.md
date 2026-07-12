# Query GNSS Connection Status

> Source: https://seer-group.feishu.cn/wiki/CAHCwOhkLiokQ0kJGumcgYUOn6f (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **API number**: 1760 (0x06e0)
- **Name**: robot_status_gnsscheck_req
- **Description**: GNSS connection status inquiry
- **JSON data area**: See table below

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| id | string | GNSS id | YES |

### Request Example

```
// Query the GNSS connection status with the id of g1
// {"id":"g1"}
5A 01 00 00 00 00 00 0B 06 E0 06 E0 00 00 00 00
7B 22 69 64 22 3A 22 67 31 22 7D
```

## Response

- **API number**: 11760 (0x2DF0)
- **Name**: robot_status_gnsscheck_res
- **Description**: response of GNSS connection status inquiry
- **JSON data area**: See table below

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| alive | bool | GNSS connection status: not connected=false;<br>connected=true | YES |
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

### Response Example

```json
{
    "alive": false,
    "create_on": "2022-01-06T18:02:45.960Z",
    "ret_code": 0
}
```
