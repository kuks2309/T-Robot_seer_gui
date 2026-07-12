# Delete Robot Script

> Source: https://seer-group.feishu.cn/wiki/N2IDwOXPhi34PtkfWXscGS9Rn8c (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

## Request

- **Code**: 4023 (0x0FB7)
- **Name**: robot_config_removescript_req
- **Description**: Delete robot script
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| type | string | Type of robot script, 'module' = institutional script, 'genetic' = universal script | No |
| relative_path | string | Script relative directory, same as in script query | No |

### Request Example

The following indicates the deletion of the robot mechanism script syspy/addMoveTaskList.py

```json
{
  "type": "module",
  "relative_path": "syspy/addMoveTaskList.py"
}
```

## Response

- **Code**: 14023 (0x36C7)
- **Name**: robot_config_removescript_res
- **Description**: Delete the response of the robot script
- **JSON data area**: see below

| Field name | Type | Description | Can default |
|---|---|---|---|
| ret_code | number | API error code | Yes |
| create_on | string | API upload timestamp | Yes |
| err_msg | string | Error message | Yes |

### Response Example

```json
{
  "create_on":"2024-05-07T11:57:34.980+0800",
  "ret_code":0
}
```
