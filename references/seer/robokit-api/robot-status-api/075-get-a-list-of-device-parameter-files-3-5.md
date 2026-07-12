# Get a List of Device Parameter Files (3.5)

> Source: https://seer-group.feishu.cn/wiki/XmX8ws9wgiBArPks2XscOhgXnfe (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

> Note: The content of this page in the source wiki appears identical to "Download Device Parameter File (3.5)" except for the request code (1915), and may be a source-page copy artifact. It is reproduced as published.

## Request

- **Code**: 1915 (0x077B)
- **Name**: robot_status_download_device_param_req
- **Description**: Download device parameter file
- **JSON area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| path | string | File path | No |

- **Data area**: none

### Request Example

```json
{
    "path": "robot1.model"
}
```

## Response

- **Code**: 11914 (0x2E8A)
- **Name**: robot_status_download_device_param_res
- **Description**: Response to download device parameter file
- **JSON data area**: see below

If no error occurs, the content in the data area is the file content

If an error occurs, the response example is as follows:

### Response Example

```json
{
    "create_on": "2021-11-10T15:45:30.077Z",
    "err_msg": "file not exist",
    "ret_code": 40055
}
```
