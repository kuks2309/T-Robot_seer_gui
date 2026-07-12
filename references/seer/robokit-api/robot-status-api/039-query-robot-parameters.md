# Query Robot Parameters

> Source: https://seer-group.feishu.cn/wiki/RA0iw3e1TiTpCSkctrtcxDbTnZc (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **API number**: 1400 (0x0578)
- **Name**: robot_status_params_req
- **Description**: Robot parameters inquiry
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| plugin | string | The name of the plug-in. If it defaults (empty), it indicates to inquire all the parameters of all plug-ins. | YES |
| param | string | Parameter name. If plugin exists, but param defaults (empty), it means to inquire all the parameters of the plugin. Otherwise it is to inquire the specified parameters of the plugin. | YES |

Data Example:

Inquiring the MaxAcc parameter of the MoveFactory plug-in is shown in the following.

```json
{
    "plugin": "MoveFactory",
    "param": "MaxAcc"
}
```

### Request Example

Omitted.

## Response

- **API number**: 11400 (0x2C88)
- **Name**: robot_status_params_res
- **Description**: Response of robot parameters inquiry
- **JSON data area**: see below.

`plugin = "MoveFactory", param = "MaxAcc"`, the response data area of inquiring the MaxAcc parameter of the MoveFactory plug-in is as follows:

```json
{
    "MoveFactory": { 
    // Only when the query is successful, the plug-in does not exist, the parameter does not exist or other errors occur, please see ret_code
        "MaxAcc": {
            "value": 0.5,    // The value field indicates its value, and the value type varies with the parameter. For the value type of each parameter, refer to Appendix 3
            "defaultValue": 0.5,   // default value
            "minValue": 0.0,       // minimum value
            "maxValue": 10.0,      // maximum value
            "desc": "maximum acceleration",   // description
            "group": "Navigation", // group
            "advanced": false,     // advanced parameters
            "type": "double"       // parameter's type
        }
    },
    "ret_core": 0, // default
    "err_msg": ""  // default
}
```

`plugin = "NetProtocol", param is default or param=""`, querying all parameters of the NetProtocol plugin is shown as follows:

```json
{
    "NetProtocol": {
    // Only when the query is successful, the plug-in does not exist or other errors occur, please see ret_code
        // suppose NetProtocol has two parameters: defaultAutoMode, ControlMotionDuration
        "defaultAutoMode": {
            "value": false,
            "defaultValue": false,
            "desc": "The default mode is automatic after start",
            "group": "Network",
            "advanced": false,
            "type": "bool"
        },
        "ControlMotionDuration": {
            "value": 500,
            "defaultValue": 500,
            "minValue": 0,
            "maxValue": 5000,
            "desc": "The duration of open-loop motion command delivery speed(ms)",
            "group": "Network",
            "advanced": true,
            "type": "uint32"
        }
    },
    "ret_core": 0, // default
    "err_msg": ""  // default
}
```

`plugin is default or plugin=""`, query all parameters:

```json
{
    // If there is no error, all plug-ins and all the parameters included in their runtime will be listed in the following form. This is just an example. There will be many plug-ins and parameters in actual runtime. Please refer to Appendix 3 for specific plug-in and parameter descriptions.
    "NetProtocol": {
        "defaultAutoMode": {
            "value": false,
            "defaultValue": false,
            "desc": "The default mode is automatic after start",
            "group": "Network",
            "advanced": false,
            "type": "bool"
        },
       "ControlMotionDuration": {
            "value": 500,
            "defaultValue": 500,
            "minValue": 0,
            "maxValue": 5000,
            "desc": "Duration of open-loop motion command delivery speed(ms)",
            "group": "Network",
            "advanced": true,
            "type": "uint32"
        }
    },
    "MoveFactory": {
        "MaxAcc": {
            "value": 0.5,
            "defaultValue": 0.5,
            "minValue": 0.0,
            "maxValue": 10.0,
            "desc": "maximum acceleration",
            "group": "Navigation",
            "advanced": false,
            "type": "double"
        },
        "MaxSpeed": {
            "value": 0.3,
            "defaultValue": 0.5,
            "minValue": 0.0,
            "maxValue": 10.0,
            "desc": "maximum speed",
            "group": "Navigation",
            "advanced": false,
            "type": "double"
        },
        "MaxRotAcc": {
            "value": 60,
            "defaultValue": 60,
            "minValue": 0.0,
            "maxValue": 360.0,
            "desc": "maximum  angular acceleration",
            "group": "Navigation",
            "advanced": false,
            "type": "double"
        },
        "MaxRotSpeed": {
            "value": 90,
            "defaultValue": 60,
            "minValue": 0.0,
            "maxValue": 360.0,
            "desc": "maximum angular velocity",
            "group": "Navigation",
            "advanced": false,
            "type": "double"
        }
        // ...
    },
    // ....
    "ret_core": 0, // default
    "err_msg": ""  // default
}
```
