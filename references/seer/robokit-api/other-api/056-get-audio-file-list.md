# Get Audio File List

> Source: https://seer-group.feishu.cn/wiki/KSG9wzG8KiNFoxkHgn9cFpmdnyb (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

## Request

- **API number**: 6033 (0x1791)
- **Name**: robot_other_audio_list_req
- **Description**: Get list of audio files.
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 17 91 00 00 00 00 00 00
```

## Response

- **API number**: 16033 (0x3EA1)
- **Name**: robot_other_audio_list_res
- **Description**: Response of getting list of audio files
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| audios | Array[string] | An array of all audio file names stored on the robot | NO |
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

### Response Example

```json
{
  "audios": [
    "astern",
    "block",
    "collision",
    "error",
    "lowBattery",
    "navigation",
    "reached",
    "rotate",
    "taskfinished",
    "turnleft",
    "turnright"
  ],
  "ret_code": 0
}
```

```
5A 01 00 01 00 00 00 91 3E A1 17 91 00 00 00 00
7B 22 61 75 64 69 6F 73 22 3A 5B 22 61 73 74 65 
72 6E 22 2C 22 62 6C 6F 63 6B 22 2C 22 63 6F 6C 
6C 69 73 69 6F 6E 22 2C 22 65 72 72 6F 72 22 2C 
22 6C 6F 77 42 61 74 74 65 72 79 22 2C 22 6E 61 
76 69 67 61 74 69 6F 6E 22 2C 22 72 65 61 63 68 
65 64 22 2C 22 72 6F 74 61 74 65 22 2C 22 74 61 
73 6B 66 69 6E 69 73 68 65 64 22 2C 22 74 75 72 
6E 6C 65 66 74 22 2C 22 74 75 72 6E 72 69 67 68 
74 22 5D 2C 22 72 65 74 5F 63 6F 64 65 22 3A 30 
7D
```
