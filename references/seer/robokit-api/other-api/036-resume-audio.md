# Resume Audio

> Source: https://seer-group.feishu.cn/wiki/Pj8Fw1pYpi2BejkRWSFcCPUDnzd (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

> Note: Resume from where it was paused.

## Request

- **API number**: 6011 (0x177B)
- **Name**: robot_other_resume_audio_req
- **Description**: Resume audio.
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 17 7B 00 00 00 00 00 00
```

## Response

- **API number**: 16011 (0x3E8B)
- **Name**: robot_other_resume_audio_res
- **Description**: Response of resuming audio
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
5A 01 00 01 00 00 00 0E 3E 8B 17 7B 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
