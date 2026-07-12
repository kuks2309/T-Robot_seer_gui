# Restore Robot Params

> Source: https://seer-group.feishu.cn/wiki/BILpwBn27icL9Dko4JycED6Hn3g (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

> Note: Refer to Robot Parameters Inquiry to set params which need to restore.

## Request

- **API number**: 4102 (0x1006)
- **Name**: robot_config_reloadparams_req
- **Description**: restore robot params
- **JSON data area**: See table below

> Note: Request data is JSON object, keys are different plugin names, values as params which need to be modified in the plugin, are JSON object.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| params | string array | list of params which need to restore. If it's null, restore all params in the plugin. | YES |
| plugin | string | plugin name | YES |

Restore params in NetProtocol and MoveFactory

### Request Example

```json
[
  {
    "params": [
      "RobotNote"                                        // Param name
    ],
    "plugin": "NetProtocol"                        // Plugin name
  },
  {
    "params": [
      "3DCameraHole"
    ],
    "plugin": "MoveFactory"
  }
]
```

## Response

- **API number**: 14102 (0x3716)
- **Name**: robot_config_reloadparams_res
- **Description**: response of restore robot params
- **JSON data area**: See table below

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

### Response Example

```json
{
  "create_on":"2024-05-07T13:49:33.208+0800",
  "ret_code":0
}
```
