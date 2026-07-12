# Query Robot Sound Status

> Source: https://seer-group.feishu.cn/wiki/FqM7wslQKi8ENgkuRUUcyplEniS (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Code**: 1850 (0x073A)
- **Name**: robot_status_sound_req
- **Description**: query the name of the currently playing audio
- **JSON data area**: None

### Request Example

```
5A 01 00 00 00 00 00 00 07 3A 07 3A 00 00 00 00
```

## Response

- **Code**: 11850 (0x2E4A)
- **Name**: robot_status_sound_res
- **Description**: response to query the name of the currently playing audio
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| status | number | Current audio playback status | Yes |
| sound_name | string | The name of the currently playing audio | Yes |
| loop | bool | Whether audio playback loops | Yes |
| count | number | Audio playback remaining times | Yes |
| ret_code | number | API error code | Yes |
| create_on | string | API upload timestamp | Yes |
| err_msg | string | Error message | Yes |

### Response Example

```json
{
  "create_on": "2022-06-10T14:45:41.849Z",
  "ret_code": 0,
  "status": 0,
  "sound_name": "",
  "loop": "false",
  "count": 0
}
```
