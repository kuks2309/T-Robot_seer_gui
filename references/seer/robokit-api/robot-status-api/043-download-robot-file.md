# Download robot file

> Source: https://seer-group.feishu.cn/wiki/YCqBwpRUCixjT1kcIqscutZcnUh (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Number**: 1800 (0x0708)
- **Name**: robot_status_downloadfile_req
- **Description**: Download robot file
- **JSON Data Area**: See the table below

| Field Name | Type | Description | Can be defaulted |
|---|---|---|---|
| type | string | The type of robot file, "app" = files under the robot program directory, "users" = files under the robot user directory | Yes |
| file_path | string | Relative path of the robot file, corresponding to the file type specified by type | Yes |

### Request Example

The following represents the translation script file under the download robot program directory `rbk.ts`

```json
{
    "type": "app",
    "file_path": "rbk.ts"
}
```

```
5A 01 00 00 00 00 00 23 07 08 00 00 00 00 00 00 
7B 22 74 79 70 65 22 3A 22 61 70 70 22 2C 22 66 69 6C 65 5F 70 61 74 68 22 3A 22 72 62 6B 2E 73 68 22 7D
```

## Response

- **Number**: 11800 (0x2E18)
- **Name**: robot_status_downloadfile_res
- **Description**: Response for downloading robot file
- **JSON Data Area**: See below

If no error occurs, the content in the data area is the content of the file

If an error occurs, the response example is as follows:

### Response Example

```json
{
    "create_on": "2021-11-10T15:45:30.077Z",
    "err_msg": "file not exist",
    "ret_code": 40055
}
```
