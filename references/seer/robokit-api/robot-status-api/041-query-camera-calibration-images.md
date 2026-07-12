# Query camera calibration images

> Source: https://seer-group.feishu.cn/wiki/LrjBwZ2Q6ieHYSkrvX2cLxVynhd (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Number**: 1668 (0x0684)
- **Name**: robot_status_cameradata_req
- **Description**: Query camera calibration images
- **JSON Data Area**: See the table below

| Field Name | Type | Description | Can be defaulted |
|---|---|---|---|
| type | string | Image types currently supported include "2D_image", "2D_recognition", and "recognize_all" | No |
| tag | string | Recognition file, only used when type is "2D_recognition" or "recognize_all" | No |

### Request Example

```json
//2D_image
{
    "type":"2D_image"
}
```

```json
//recognize_all
{
    "tag": "chargerspot/fork.chargerspot",
    "type": "recognize_all"
}
```

## Response

- **Number**: 11668 (0x2D94)
- **Name**: robot_status_cameradata_res
- **Description**: Response for querying camera calibration images
- **JSON Data Area**: See below
  - If no error occurs, the content in the data area is image data
  - When the request fails, return the json shown in the following table

| Field Name | Type | Description | Can be defaulted |
|---|---|---|---|
| ret_code | number | API Error Code | Yes |
| create_on | string | API Upload Timestamp | Yes |
| err_msg | string | Error Message | Yes |

### Response Example

```json
{
    "create_on": "2025-09-04T09:25:11.154+0800",
    "err_msg": "param: not supported yet",
    "ret_code": 40003
}
```
