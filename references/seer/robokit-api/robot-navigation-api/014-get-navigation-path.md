# Get Navigation Path

> Source: https://seer-group.feishu.cn/wiki/A2vSwP6ioiV6Z6kEAUJcLFVfnJr (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Navigation API

The request only returns the planned path to the target point using path navigation, without actually performing navigation.

## Request

- **Code**: 3053 (0x0BED)
- **Name**: robot_task_target_path_req
- **Description**: Get the path of the path navigation
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| id | string | ID of the target site | No |
| return_stations | object | Return the storage bin information bound to the site | Yes |

### Request Example

Example 1: Query the path to AP25.

```
5A 01 00 01 00 00 00 0D 0B ED 00 00 00 00 00 00
// path inquiry to AP25 {"id":"AP25"}, and the data area after serialization is:
7B 22 69 64 22 3A 22 41 50 32 35 22 7D
```

Example 2: Query the path to "LM2" and return the storage bin information corresponding to the point on the path.

```json
{"id":"LM2","return_stations":true}
```

## Response

- **Code**: 13053 (0x32FD)
- **Name**: robot_task_target_path_res
- **Description**: Get the response of the path navigation path
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| path | array[string] | Sites on the sequential path | Yes |
| ret_code | number | API error code | Yes |
| create_on | string | API upload timestamp | Yes |
| err_msg | string | Error message | Yes |

### Response Example

Example 1:

```json
// Get the path navigation to AP25, but do not execute the navigation
{
  "path": [
    "AP10",
    "AP11",
    "AP69",
    "AP13",
    "AP65",
    "AP14",
    "AP15",
    "AP16",
    "AP17",
    "LM41",
    "AP68",
    "AP63",
    "LM38",
    "LM58",
    "AP22",
    "AP23",
    "AP24",
    "AP25"
  ],
  "ret_code": 0
}
```

```
5A 01 00 01 00 00 00 95 32 FD 0B ED 00 00 00 00
// The actual data area is
7B 22 70 61 74 68 22 3A 5B 22 41 50 31 30 22 2C
22 41 50 31 31 22 2C 22 41 50 36 39 22 2C 22 41
50 31 33 22 2C 22 41 50 36 35 22 2C 22 41 50 31
34 22 2C 22 41 50 31 35 22 2C 22 41 50 31 36 22
2C 22 41 50 31 37 22 2C 22 4C 4D 34 31 22 2C 22
41 50 36 38 22 2C 22 41 50 36 33 22 2C 22 4C 4D
33 38 22 2C 22 4C 4D 35 38 22 2C 22 41 50 32 32
22 2C 22 41 50 32 33 22 2C 22 41 50 32 34 22 2C
22 41 50 32 35 22 5D 2C 22 72 65 74 5F 63 6F 64
65 22 3A 30 7D
```

Example 2:

```json
{
        "create_on": "2024-12-11T17:17:26.929+0800",
        "path": ["LM2"],
        "ret_code": 0,
        "stations": {
                "LM2": {
                        "bin_locations": [{
                                "class_name": "GeneralLocation",
                                "desc": "",
                                "group_name": "",
                                "instance_name": "Loc-2-1",        // Storage bin name
                                "point_name": "LM2",               // Site location
                                "pos": {                           // Storage bin coordinates
                                        "x": -2.239,
                                        "y": -0.739,
                                        "z": 0
                                },
                                "property": [{                     // Storage bin attributes
                                        "key": "points",
                                        "string_value": "[{\"x\":-2.3887513424043596,\"y\":-0.8893279015732394},{\"x\":-2.0887513424043593,\"y\":-0.8893279015732394},{\"x\":-2.0887513424043593,\"y\":-0.5893279015732393},{\"x\":-2.3887513424043596,\"y\":-0.5893279015732393}]",
                                        "tag": "",
                                        "type": "json",
                                        "value": ""
                                }, {
                                        "key": "binTask",
                                        "string_value": "",
                                        "tag": "",
                                        "type": "json",
                                        "value": ""
                                }]
                        }, {
                                "class_name": "GeneralLocation",
                                "desc": "",
                                "group_name": "",
                                "instance_name": "Loc-3-1",
                                "point_name": "LM2",
                                "pos": {
                                        "x": -1.778,
                                        "y": -0.723,
                                        "z": 0
                                },
                                "property": [{
                                        "key": "points",
                                        "string_value": "[{\"x\":-1.927709785805317,\"y\":-0.8727137914255261},{\"x\":-1.627709785805317,\"y\":-0.8727137914255261},{\"x\":-1.627709785805317,\"y\":-0.572713791425526},{\"x\":-1.927709785805317,\"y\":-0.572713791425526}]",
                                        "tag": "",
                                        "type": "json",
                                        "value": ""
                                }, {
                                        "key": "binTask",
                                        "string_value": "",
                                        "tag": "",
                                        "type": "json",
                                        "value": ""
                                }]
                        }, {
                                "class_name": "GeneralLocation",
                                "desc": "",
                                "group_name": "",
                                "instance_name": "Loc-3-2",
                                "point_name": "LM2",
                                "pos": {
                                        "x": -1.778,
                                        "y": -0.723,
                                        "z": 1
                                },
                                "property": [{
                                        "key": "points",
                                        "string_value": "[{\"x\":-1.927709785805317,\"y\":-0.8727137914255261},{\"x\":-1.627709785805317,\"y\":-0.8727137914255261},{\"x\":-1.627709785805317,\"y\":-0.572713791425526},{\"x\":-1.927709785805317,\"y\":-0.572713791425526}]",
                                        "tag": "",
                                        "type": "json",
                                        "value": ""
                                }, {
                                        "key": "binTask",
                                        "string_value": "",
                                        "tag": "",
                                        "type": "json",
                                        "value": ""
                                }]
                        }, {
                                "class_name": "GeneralLocation",
                                "desc": "",
                                "group_name": "",
                                "instance_name": "Loc-3-3",
                                "point_name": "LM2",
                                "pos": {
                                        "x": -1.778,
                                        "y": -0.723,
                                        "z": 2
                                },
                                "property": [{
                                        "key": "points",
                                        "string_value": "[{\"x\":-1.927709785805317,\"y\":-0.8727137914255261},{\"x\":-1.627709785805317,\"y\":-0.8727137914255261},{\"x\":-1.627709785805317,\"y\":-0.572713791425526},{\"x\":-1.927709785805317,\"y\":-0.572713791425526}]",
                                        "tag": "",
                                        "type": "json",
                                        "value": ""
                                }, {
                                        "key": "binTask",
                                        "string_value": "",
                                        "tag": "",
                                        "type": "json",
                                        "value": ""
                                }]
                        }, {
                                "class_name": "GeneralLocation",
                                "desc": "",
                                "group_name": "",
                                "instance_name": "Loc-3-4",
                                "point_name": "LM2",
                                "pos": {
                                        "x": -1.778,
                                        "y": -0.723,
                                        "z": 3
                                },
                                "property": [{
                                        "key": "points",
                                        "string_value": "[{\"x\":-1.927709785805317,\"y\":-0.8727137914255261},{\"x\":-1.627709785805317,\"y\":-0.8727137914255261},{\"x\":-1.627709785805317,\"y\":-0.572713791425526},{\"x\":-1.927709785805317,\"y\":-0.572713791425526}]",
                                        "tag": "",
                                        "type": "json",
                                        "value": ""
                                }, {
                                        "key": "binTask",
                                        "string_value": "",
                                        "tag": "",
                                        "type": "json",
                                        "value": ""
                                }]
                        }],
                        "r": -0.0,            // Site orientation (rad)
                        "x": -2.573,          // Site x-coordinate (m)
                        "y": 0.013            // Site y-coordinate (m)
                }
        }
}
```
