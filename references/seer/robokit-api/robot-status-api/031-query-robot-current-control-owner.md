# Query Robot Current Control Owner

> Source: https://seer-group.feishu.cn/wiki/SXQvwrEOAiQy1Mk4NMYc4GNNnR7 (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **API number**: 1060 (0x0424)
- **Name**: robot_status_current_lock_req
- **Description**: Robot current lock inquiry
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 03 EF 00 00 00 00 00 00
```

## Response

- **API number**: 11060 (0x2B34)
- **Name**: robot_status_current_lock_res
- **Description**: Response of robot current lock inquiry
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| locked | boolean | Whether current control is locked | NO |
| ip | string | Control owner IP address | YES |
| port | Interger | Control owner port number | YES |
| type | uint8_t | Types of control right owner<br>0x00=default<br>0x02=roboshop<br>0xDD=srd | YES |
| nick_name | string | Control owner nickname | YES |
| time_t | number | Timestamp of locked control (s) | YES |
| desc | string | Description of control right owner | YES |
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

### Response Example

```json
{
  "desc": "",
  "ip": "183.192.159.190",
  "locked": true,
  "nick_name": "srd-seer-mizhan",
  "port": 52681,
  "ret_code": 0,
  "time_t": 1611562267,
  "type": 0
}
```

```json
{
  "locked": false
}
```
