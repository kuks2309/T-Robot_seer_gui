# Query List of GNSS Devices

> Source: https://seer-group.feishu.cn/wiki/XR5Vw49ksicC1CkSjh1c8CZxnnh (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **API number**: 1761 (0x06E1)
- **Name**: robot_status_gnss_list_req
- **Description**: List of GNSS devices inquiry
- **JSON data area**: None

### Request Example

```
5A 01 00 00 00 00 00 00 06 E1 06 E1 00 00 00 00
```

## Response

- **API number**: 11761 (0x2DF1)
- **Name**: robot_status_gnss_list_res
- **Description**: response of list of GNSS devices inquiry
- **JSON data area**: None

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| list | string array | List of GNSS devices | YES |
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

### Response Example

```json
{
    "list": ["a","b","c","d"],
    "create_on": "2022-01-06T18:02:45.960Z",
    "ret_code": 0
}
```
