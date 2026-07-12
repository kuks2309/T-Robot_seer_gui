# Reset GNSS Configuration

> Source: https://seer-group.feishu.cn/wiki/AK5hwTid9ivjpokvvEqc6saOn1c (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

## Request

- **API number**: 4460 (0x116c)
- **Name**: robot_config_reset_gnss_req
- **Description**: reset GNSS configuration
- **JSON data area**: See table below

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| id | string | GNSS id | YES |

### Request Example

```
// reset GNSS config which id is g1
// {"id":"g1"}
5A 01 00 00 00 00 00 0B 11 6C 11 6C 00 00 00 00
7B 22 69 64 22 3A 22 67 31 22 7D
```

## Response

- **API number**: 14460 (0x387c)
- **Name**: robot_config_reset_gnss_res
- **Description**: response of resetting GNSS config
- **JSON data area**: See table below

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
