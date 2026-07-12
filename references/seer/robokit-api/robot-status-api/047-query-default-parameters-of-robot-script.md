# Query Default Parameters of Robot Script

> Source: https://seer-group.feishu.cn/wiki/H2a2wY5E0iyklmkHYzSctXxnnI7 (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Code**: 1508 (0x05E4)
- **Name**: robot_status_script_args_req
- **Description**: Query robot script default parameters.
- **JSON data area**: See table below.

| Field name | Type | Description | Can default |
|---|---|---|---|
| type | string | Type of robot script, 'module' = institutional script, 'genetic' = universal script. | No |
| relative_path | string | Script relative directory, same as in the Query List of Robot Scripts. | No |

### Request Example

The following represents the default parameters for querying the robot mechanism script syspy/addMoveTaskList.py

```json
{
        "type": "module",
        "relative_path": "syspy/addMoveTaskList.py"
}
```

## Response

- **Code**: 11508 (0x2CF4)
- **Name**: robot_status_script_args_res
- **Description**: Query the response of robot script default parameters.
- **JSON data area**: See table below.

| Field name | Type | Description | Can default |
|---|---|---|---|
| default_args | object | Script default parameters. | Yes |
| ret_code | number | API error code. | Yes |
| create_on | string | API upload timestamp. | Yes |
| err_msg | string | Error message. | Yes |

> Please note that if the parameter description and script description contain Chinese, the response will convert the Chinese to Unicode encoded string. Users need to manually convert it to the original text.

### Response Example

```json
{
        "create_on": "2022-11-07T13:54:08.368Z",
        "default_args": {
                "move_task_list": {
                        "tips": "\u4efb\u52a1",                                                                // unicode: task
                        "type": "json",
                        "unit": "",
                        "value": ""
                }
        },
        "ret_code": 0
}
```
