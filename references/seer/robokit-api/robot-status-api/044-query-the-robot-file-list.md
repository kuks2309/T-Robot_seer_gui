# Query the robot file list

> Source: https://seer-group.feishu.cn/wiki/ZdVHwgKe7iQp8akBS1rcwUu2n3g (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Number**: 1798 (0x0706)
- **Name**: robot_status_listfile_req
- **Description**: Query the robot file list
- **JSON Data Area**: See the table below

| Field Name | Type | Description | Can be defaulted |
|---|---|---|---|
| type | string | The type of robot file, "app" = file under the robot program directory, "users" = file under the robot user directory | No |
| path | string | Relative path of the robot folder, targeting the file type specified by type | No |

### Request Example

The following represents the directory list under the `resources/rawmaps` folder in the query robot resource directory

```json
{
        "type": "users",
        "path": "resources/rawmaps"
}
```

## Response

- **Number**: 11798 (0x2E16)
- **Name**: robot_status_listfile_res
- **Description**: Response of querying robot file list
- **JSON Data Area**: See below

| Field Name | Type | Description | Can be defaulted |
|---|---|---|---|
| type | string | The type of robot file, "app" = file under the robot program directory, "users" = file under the robot user directory | No |
| path | string | Relative path of the robot folder, targeting the file type specified by type | No |
| entries | object array | is a JSON array of directory lists, with each directory being a JSON object. It contains the directory name `name: string` and the folder flag `is_directory: bool`, details can be found in the example. | Yes |
| ret_code | number | API Error Code | Yes |
| create_on | string | API Upload Timestamp | Yes |
| err_msg | string | Error Message | Yes |

### Response Example

```json
{
  "create_on": "2022-10-31T15:55:42.120Z",
  "entries": [{
    "is_directory": false,
    // Is it a folder: false=no, true=yes
    "name": "robokit_2022-08-19_15-45-50.rawmap" // File Name
  },
  {
    "is_directory": false,
    "name": "robokit_2022-08-19_15-45-42.rawmap"
  },
  {
    "is_directory": false,
    "name": "robokit_2022-08-19_15-45-59.rawmap"
  }],
  "path": "resources/rawmaps",
  "ret_code": 0,
  "type": "users"
}
```
