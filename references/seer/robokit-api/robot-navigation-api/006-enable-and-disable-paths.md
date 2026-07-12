# Enable and Disable Paths

> Source: https://seer-group.feishu.cn/wiki/P1Upwbh0XiWDExkjj71csQebnoc (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Navigation API

(3.4.6.13+)

## Request

- **Code**: 3059 (0x0BF3)
- **Name**: robot_task_path_req
- **Description**: Enable and disable paths.
- **JSON data area**: See table below.

### 1. Disable path

| Field name | Type | Description | Can default |
|---|---|---|---|
| disablePath | json string | Disabled path name, json string format is {"id": "path name"} | No |

### 2. Enable path

| Field name | Type | Description | Can default |
|---|---|---|---|
| enablePath | json string | Enabled path name, json string format is {"id": "path name"} | No |

### 3. Check the path

See request example.

### Request Example

1. Disable path.

```json
{"disablePath":{"id":"LM1-LM2"}}
```

2. Enable path.

```json
{"enablePath":{"id":"LM1-LM2"}}
```

3. Check the path.

```json
["getDisablePath"]
```

## Response

- **Code**: 13059 (0x3303)
- **Name**: robot_task_path_res
- **Description**: Enable and disable paths.
- **JSON data area**: See table below.

### 1. Disable path

Returns "True" normally; if the JSON format is abnormal, returns the string that parses the exception in the err_msg, as follows.

| Field name | Type | Description | Can default |
|---|---|---|---|
| ret_code | number | API error code | Yes |
| create_on | string | API upload timestamp | Yes |
| err_msg | string | Error message | Yes |

### 2. Enable path

Returns "True" normally; if the JSON format is abnormal, returns the string that parses the exception in the err_msg, as follows.

| Field name | Type | Description | Can default |
|---|---|---|---|
| ret_code | number | API error code | Yes |
| create_on | string | API upload timestamp | Yes |
| err_msg | string | Error message | Yes |

### 3. Check the path

If the path has been disabled before the query, return the disabled path in the format of ["site name-site name"]; if the path has not been disabled, return "No disabled path."; if the JSON format is abnormal, return the parsed abnormal string, as follows.

| Field name | Type | Description | Can default |
|---|---|---|---|
| ret_code | number | API error code | Yes |
| create_on | string | API upload timestamp | Yes |
| err_msg | string | Error message | Yes |

### Response Example

```
//When all is well with disabled or enabled paths
True
//Query path: When the path is disabled
["LM1-LM2"]
//Query path: when the path is enabled
No disabled path.
```
