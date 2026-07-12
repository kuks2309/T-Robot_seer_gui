# Query the Storage Bin Information Bound to the Site

> Source: https://seer-group.feishu.cn/wiki/YHQTwki6iia8VukqYNmcLmCVnxg (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Code**: 1310 (0x051e)
- **Name**: robot_status_station_bin_locations_req
- **Description**: query the storage bin information bound to the site
- **JSON data area**: see table below
- **RBK Version**: 3.4.7 +

| Field name | Type | Description | Can default |
|---|---|---|---|
| stations | array[string] | Site list | No |

### Request Example

```
//{"stations":["LM1"]}
5A 01 00 00 00 00 00 14 05 1E 05 1E 00 00 00 00
7B 22 73 74 61 74 69 6F 6E 73 22 3A 5B 22 4C 4D
31 22 5D 7D
```

## Response

- **Code**: 11310 (2c2e)
- **Name**: robot_status_station_bin_locations_res
- **Description**: response to query storage bin information bound to the site
- **JSON data area**: see table below

> If the JSON object in the response data contains key-value pairs not mentioned in the API, they can be ignored and their meaning does not need to be considered. This note will not be repeated below.

### Response Example

```json
{
        "create_on": "2024-12-11T17:27:39.445+0800",
        "ret_code": 0,
        "stations": {
                "LM1": {
                        "bin_locations": [{
                                "class_name": "GeneralLocation",
                                "desc": "",
                                "group_name": "",
                                "instance_name": "Loc-1-1",
                                "point_name": "LM1",
                                "pos": {
                                        "x": -0.233,
                                        "y": -0.723,
                                        "z": 0
                                },
                                "property": [{
                                        "key": "points",
                                        "string_value": "[{\"x\":-0.3825975420679854,\"y\":-0.8727137914255261},{\"x\":-0.0825975420679854,\"y\":-0.8727137914255261},{\"x\":-0.0825975420679854,\"y\":-0.572713791425526},{\"x\":-0.3825975420679854,\"y\":-0.572713791425526}]",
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
                                "instance_name": "Loc-4-1",
                                "point_name": "LM1",
                                "pos": {
                                        "x": 0.27,
                                        "y": -0.731,
                                        "z": 0
                                },
                                "property": [{
                                        "key": "points",
                                        "string_value": "[{\"x\":0.1199792899003402,\"y\":-0.8810208464993827},{\"x\":0.41997928990034017,\"y\":-0.8810208464993827},{\"x\":0.41997928990034017,\"y\":-0.5810208464993828},{\"x\":0.1199792899003402,\"y\":-0.5810208464993828}]",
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
                        "r": 0.0021,
                        "x": -0.05,
                        "y": 0.013
                }
        }
}
```
