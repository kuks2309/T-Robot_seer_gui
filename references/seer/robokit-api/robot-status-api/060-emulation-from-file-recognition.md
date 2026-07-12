# Emulation from File Recognition

> Source: https://seer-group.feishu.cn/wiki/EEEOwvhSEiqPhdkCB2acv4ednXc (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Code**: 1676 (0x068C)
- **Name**: robot_status_recofiles_req
- **Description**: Simulation from file recognition.
- **JSON data area**: See table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| type | string | Request type:<br>getRecoverFilesName = Get file list<br>recoFromFile = Recognize from file | No |
| fileExtension | string | File suffix, used when type is getRecoverFilesName, pcd or jpg | No |
| filesName | array | File name, used when type is recoFromFile | No |
| recoModelPath | string | Model path, used when type is recoFromFile | No |

### Request Example

Get file list

```json
{
        "type":  "getRecoFilesName",
        "fileExtension": "pcd"                //pcd or jpg
}
```

Recognize from file

```json
{
  "type":  "recoFromFile",
  "filesName": [
    "/usr/local/.Seer/roboview/1.pcd",
    "/usr/local/.Seer/roboview/2.pcd"
  ]
  "recoModelPath":"pallet/p0001.pallet"
}
```

## Response

- **Code**: 11675 (0x2D9C)
- **Name**: robot_status_recofiles_res
- **Description**: Response of simulation from file recognition.
- **JSON data area**: See table below.

| Field name | Type | Description | Can default |
|---|---|---|---|
| type | string | Request type:<br>getRecoverFilesName = Get file list<br>recoFromFile = Recognize from file | No |
| filesName | array | File name, used when type is getRecomFilesName. | No |
| results | string | Rbk::protocol::Message_RecognizeResultList format serialized string, used when type is recoFromFile. | No |
| ret_code | number | API error code | Yes |
| create_on | string | API upload timestamp | Yes |
| err_msg | string | Error message | Yes |

### Response Example

Get file list

```json
{
  "type":  "getRecoFilesName",
  "filesName": [
    "/usr/local/.Seer/roboview/1.pcd",
    "/usr/local/.Seer/roboview/2.pcd"
  ]
}
```

Get from file

```json
{
  "type":  "recoFromFile",
  "results":                   //rbk::protocol::Message_RecognizeResultList Format serialized strings
}
```
