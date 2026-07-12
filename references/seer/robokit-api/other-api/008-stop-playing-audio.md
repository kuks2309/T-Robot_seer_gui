# Stop Playing Audio

> Source: https://seer-group.feishu.cn/wiki/JjGCwDKRaiKZBDk0PcMcaqZAnng (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

> Note: End audio playback directly.

## Request

- **Code**: 6012 (0x177C)
- **Name**: robot_other_stop_audio_req
- **Description**: Stop playing audio
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 17 7C 00 00 00 00 00 00
```

## Response

- **Code**: 16012 (0x3E8C)
- **Name**: robot_other_stop_audio_res
- **Description**: Response to stop playing audio
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| ret_code | number | API error code | Yes |
| create_on | string | API upload timestamp | Yes |
| err_msg | string | Error message | Yes |

### Response Example

```json
{
  "ret_code": 0
}
```

```
5A 01 00 01 00 00 00 0E 3E 8C 17 7C 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
