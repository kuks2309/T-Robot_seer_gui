# Upload robot file

> Source: https://seer-group.feishu.cn/wiki/QifKwwumFirxtdkIzP3coZ9wnBL (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Number**: 1799 (0x0707)
- **Name**: robot_status_uploadfile_req
- **Description**: Upload robot file
- **JSON Data Area**: See the table below

| Field Name | Type | Description | Can be defaulted |
|---|---|---|---|
| type | string | The type of robot file, "app" = files under the robot program directory, "users" = files under the robot user directory | No |
| file_path | string | Relative path of the robot file, corresponding to the file type specified by type | No |
| Binary data of the file | Binary data of the file | Binary data of the file | Binary data of the file |

It should be noted that the data area of this API is divided into two parts: the json data area and the file binary data area. The two types of data need to be closely arranged. The arrangement order is: json data + file binary area. In this case, the **data area length** in the packet header is the length of the json data + the length of the file binary data. The 2nd and 3rd bits in the **internal use area** of the packet header need to be set to the length of the json data area.

Details of the header can be found here, where the internal use area has 6 bits, numbered starting from 0.

The sample Python program can be found here:

> Note: An embedded element on the original page could not be exported (viewable only in Feishu Docs).

### Request Example

The following indicates uploading the file `template` to the robot program directory `assets/pcd/template`

```json
{
    "type": "app",
    "file_path": "assets/pcd/template"
}
```

## Response

- **Number**: 11799 (0x2E17)
- **Name**: robot_status_uploadfile_res
- **Description**: Response to uploading robot file
- **JSON Data Area**: See below

| Field Name | Type | Description | Can be defaulted |
|---|---|---|---|
| ret_code | number | API Error Code | Yes |
| create_on | string | API Upload Timestamp | Yes |
| err_msg | string | Error Message | Yes |

### Response Example

```json
{
        "create_on": "2022-10-12T14:06:51.035Z",
        "ret_code": 0
}
```
