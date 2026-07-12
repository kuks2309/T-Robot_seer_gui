# Query Driver Params

> Source: https://seer-group.feishu.cn/wiki/Sy4yw9UyZiLxDRky91Bc8SBbnDg (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **API number**: 1750 (0x06D6)
- **Name**: robot_status_canframe_req
- **Description**: driver params inquiry
- **JSON data area**: None.

### Request Example

```
5A 01 00 00 00 00 00 00 06 D6 00 00 00 00 00 00
```

## Response

- **API number**: 11750 (0x2DE6)
- **Name**: robot_status_canframe_res
- **Description**: response of driver params inquiry
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| ID | uint32 | canid of the sent message, such as 0x601 | YES |
| Extended | bool | Whether the message is extended, generally false | YES |
| DLC | uint32 | The data length of the sent message, usually 8 | YES |
| Data | string | Message data area | YES |
| Channel | uint32 | port used, 1 or 2 | YES |

### Response Example
