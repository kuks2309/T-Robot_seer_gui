# Set Robot Params Temporarily

> Source: https://seer-group.feishu.cn/wiki/VpJmwnxheibbKvk3xvjcvUZinVe (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

> Note: Refer to Query Robot Parameters to set params.

## Request

- **API number**: 4100 (0x1004)
- **Name**: robot_config_setparams_req
- **Description**: set robot params temporarily
- **JSON data area**: See table below

> Note: Request data is JSON object, keys are different plugin names, values as params which need to be modified in the plugin, are JSON object.

Set params in NetProtocol and MoveFactory

### Request Example

```json
{
        "NetProtocol": {
                "RobotName": "RD-TEST-1",                // robot name
                "RobotNote": "test car1"                // robot note
        },
        "MoveFactory": {
                "3DCameraHole": true                        // navigation whether to use 3D camera to detect holes
        }
}
```

## Response

- **API number**: 14100 (0x3714)
- **Name**: robot_config_setparams_res
- **Description**: response of setting params temporarily
- **JSON data area**: See table below

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

### Response Example

```json
{
  "create_on": "2024-05-07T13:54:38.796+0800",
  "ret_code": 0
}
```
