# Download Audio Files

> Source: https://seer-group.feishu.cn/wiki/GjMFwRF0AiQGczkvipPcsrxpnMf (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

## Request

- **Code**: 6031 (0x178F)
- **Name**: robot_other_download_audio_req
- **Description**: Download audio files
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| name | string | Audio file name to be downloaded (excluding Enterprise Archive File) | No |

### Request Example

```
5A 01 00 01 00 00 00 0E 17 8F 00 00 00 00 00 00
```

```json
{"name":"collision"}
```

```
// Download collision
// Serialized hexadecimal data:
7B 22 6E 61 6D 65 22 3A 22 63 6F 6C 6C 69 73 69 6F 6E 22 7D
```

## Response

- **Code**: 16031 (0x3E9F)
- **Name**: robot_other_download_audio_res
- **Description**: Response to downloading audio files
- **JSON data area**: see table below

If no errors occur, the content in the data area is the file content.

If an error occurs, the response example is as follows:

### Response Example

```json
{
    "create_on": "2021-11-10T15:45:30.077Z",
    "err_msg": "audio file collision not exists",
    "ret_code": 40060
}
```
