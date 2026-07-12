# Pause Audio

> Source: https://seer-group.feishu.cn/wiki/XSHkwIQsqimK50kAohdcSIxJnJf (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

## Request

- **API number**: 6010 (0x177A)
- **Name**: robot_other_pause_audio_req
- **Description**: Pause audio.
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 17 7A 00 00 00 00 00 00
```

## Response

- **API number**: 16010 (0x3E8A)
- **Name**: robot_other_pause_audio_res
- **Description**: Response of pause audio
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
5A 01 00 01 00 00 00 0E 3E 8A 17 7A 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
