# Upload Audio Files

> Source: https://seer-group.feishu.cn/wiki/E5IywidJni0UcCkUsk3cUBErn7f (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

## Request

- **Code**: 6030 (0x178E)
- **Name**: robot_other_upload_audio_req
- **Description**: Upload audio files
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| File binary data | File binary data | File binary data | No |

The last 20 digits of the binary data in the file are the file name (excluding the suffix). The file name should only contain the following characters:

- Lowercase letters (a-z)
- Capital letters (A-Z)
- Numbers (0-9)
- Underline (_)
- Dash (-)
- Parentheses (())
- Square brackets ([])
- Less than sign (<)
- Greater than sign (>)
- Space (\ s)

The rest of the file binary data is audio file binary data.

Sample programs can refer to Upload robot files.

## Response

- **Code**: 16030 (0x3E9E)
- **Name**: robot_other_upload_audio_res
- **Description**: Response for uploading audio files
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
5A 01 00 01 00 00 00 0E 3E 9E 17 70 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
