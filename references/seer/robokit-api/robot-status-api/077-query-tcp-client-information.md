# Query TCP Client Information

> Source: https://seer-group.feishu.cn/wiki/M8pwwEs15iSpHEkTrTjcTmycnEe (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Number**: 1001 (0x03E9)
- **Name**: robot_status_client_req
- **Description**: Query TCP Client Information
- **JSON Data Area**: None

### Request Example

```
5A 01 00 00 00 00 00 D3 2A F9 03 E9 00 00 00 00
```

## Response

- **Number**: 11001 (2AF9)
- **Name**: robot_status_client_res
- **Description**: Response for querying TCP Client information
- **JSON Data Area**: See the table below

| Field Name | Type | Description | Defaultable |
|---|---|---|---|
| 19204 | number | Number of clients currently connected to port 19204 | No |
| 19205 | number | Number of clients currently connected to port 19205 | No |
| 19206 | number | Number of clients currently connected to port 19206 | No |
| 19207 | number | Number of clients currently connected to port 19207 | No |
| 19210 | number | Number of clients currently connected to port 19210 | No |
| 19204_ip | string | Clients currently connected to port 19204 | No |
| 19205_ip | string | Clients currently connected to port 19205 | No |
| 19206_ip | string | Currently connected clients on port 19206 | No |
| 19207_ip | string | Clients currently connected to port 19207 | No |
| 19210_ip | string | Clients currently connected to port 19210 | No |
| ret_code | number | API Error Code | Yes |
| create_on | string | API Upload Timestamp | Yes |
| err_msg | string | Error Message | Yes |

### Response Example

```json
{
    "19204": 3,
    "19204_ip": [
        "127.0.0.1:37812",
        "127.0.0.1:37820",
        "192.168.12.173:57574"
    ],
    "19205": 0,
    "19205_ip": [
    ],
    "19206": 0,
    "19206_ip": [
    ],
    "19207": 1,
    "19207_ip": [
        "127.0.0.1:54780"
    ],
    "19210": 0,
    "19210_ip": [
    ],
    "19301_ip": [
    ],
    "create_on": "2025-09-26T11:46:28.968+0800",
    "ret_code": 0
}
```
