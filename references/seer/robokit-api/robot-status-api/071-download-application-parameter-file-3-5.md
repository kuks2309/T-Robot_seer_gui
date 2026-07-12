# Download Application Parameter File (3.5)

> Source: https://seer-group.feishu.cn/wiki/Ha2Gw5UhSibuDPk5h1DczzTBn8g (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Code**: 1913 (0x0779)
- **Name**: robot_status_download_app_param_req
- **Description**: Download application parameters file
- **JSON area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| path | string | File path | No |

- **Data area**: none

### Request Example

```json
{
    "path": "localization/default.sloc"
}
```

## Response

- **Code**: 11913 (0x2E89)
- **Name**: robot_status_download_app_param_res
- **Description**: Download the response of the application parameter file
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
