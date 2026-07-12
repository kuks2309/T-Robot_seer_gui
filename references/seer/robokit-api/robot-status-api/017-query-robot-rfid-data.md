# Query Robot RFID Data

> Source: https://seer-group.feishu.cn/wiki/CKkuw2nUli9LN1kJOmLcc3OSnMe (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **API number**: 1015 (0x03F7)
- **Name**: robot_status_rfid_req
- **Description**: Robot RFID data inquiry
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 03 F7 00 00 00 00 00 00
```

## Response

- **API number**: 11015 (0x2B07)
- **Name**: robot_status_rfid_res
- **Description**: Response of robot RFID data inquiry
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| rfids | array[int] | All RFID tag IDs scanned, if no RFID tag is scanned, it is an empty array. | YES |
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

### Response Example

```json
{
  "ret_code": 0,
  "rfids": []
}
```
