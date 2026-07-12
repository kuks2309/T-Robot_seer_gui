# Play Audio

> Source: https://seer-group.feishu.cn/wiki/FIsKwUmUuiH05Tkt9BPcdkeNnGg (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

## Request

- **API number**: 6000 (0x1770)
- **Name**: robot_other_speaker_req
- **Description**: Play audio and specified audio file.
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
| --- | --- | --- | --- |
| name | string | Audio file name to be played (without file extension) | NO |
| loop | boolean | Whether to play in a loop (true = loop, false = no loop, if default, not loop) | YES |

### Request Example

```
5A 01 00 01 00 00 00 20 17 70 00 00 00 00 00 00
```

```json
{"name":"collision","loop":true}
```

// play collision in loop

```
7B 22 6E 61 6D 65 22 3A 22 63 6F 6C 6C 69 73 69
6F 6E 22 2C 22 6C 6F 6F 70 22 3A 74 72 75 65 7D
```

## Response

- **API number**: 16000 (0x3E80)
- **Name**: robot_other_speaker_res
- **Description**: Response of playing audio
- **JSON data area**: See table below.

| Field name | Type | Description | Whether default |
| --- | --- | --- | --- |
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | error message | YES |

### Response Example

```json
{
  "ret_code": 0
}
```

```
5A 01 00 01 00 00 00 0E 3E 80 17 70 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
