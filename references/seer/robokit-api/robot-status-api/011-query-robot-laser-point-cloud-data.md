# Query Robot Laser Point Cloud Data

> Source: https://seer-group.feishu.cn/wiki/SZcywRZC5ievYhkWQ8hc2ekCnod (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **API number**: 1009 (0x03F1)
- **Name**: robot_status_laser_req
- **Description**: Robot laser status inquiry
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| return_beams3D | boolean | Whether to return multi-line laser data, true = return, false = no return, and default is false. | YES |

### Request Example

```
5A 01 00 01 00 00 00 00 03 F1 00 00 00 00 00 00
```

## Response

- **API number**: 11009 (0x2B01)
- **Name**: robot_status_laser_res
- **Description**: Response of robot laser status inquiry
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| lasers | array | Laser data, see below for data examples | YES |
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

Data Example:

The following is the data of three laser points:

```json
{
  "lasers": [
    {
      "beams": [
        {
          "angle": -90,
          "dist": 11.722,
          "is_obstacle": false,
          "is_virtual": false,
          "rssi": 220,
          "valid": true
        },
        {
          "angle": -89.5,
          "dist": 12.3252,
          "is_obstacle": false,
          "is_virtual": false,
          "rssi": 220,
          "valid": true
        },
        {
          "angle": -89,
          "dist": 11.7744,
          "is_obstacle": false,
          "is_virtual": false,
          "rssi": 220,
          "valid": true
        }
      ],
      "device_info": {
        "device_name": "laser_sim",
        "max_angle": 90,
        "max_range": 20,
        "min_angle": -90,
        "min_range": 0,
        "pub_step": 0.5,
        "real_step": 0.5,
        "scan_freq": 50,
        "time_increment": 0
      },
      "header": {
        "data_nsec": "1523965240342673100",
        "frame_id": "/scan_0",
        "pub_nsec": "1523965240342673100",
        "seq": "0"
      },
      "install_info": {
        "upside": true,
        "x": 0,
        "y": 0,
        "yaw": 0,
        "z": 0.34
      }
    }
  ]
}
```

For the convenience of reading, the JSON data here is in an expanded form. In actual use, to reduce the data flow, the JSON data area is compact, and there will be no extra spaces and line breaks. The same applies to the following text.

### Response Example

```json
{
  "lasers": [
    {
      "beams": [
        {
          "angle": -90,
          "dist": 2.762,
          "rssi": 44.5273,
          "valid": true
        },
        {
          "angle": -89.6143,
          "dist": 2.75,
          "rssi": 44.9334,
          "valid": true
        },
        {
          "angle": -89.1,
          "dist": 2.755,
          "rssi": 44.8016,
          "valid": true
        },
        {
          "angle": -88.5857,
          "dist": 2.747,
          "rssi": 44.7736,
          "valid": true
        },
        {
          "angle": -88.0714,
          "dist": 2.758,
          "rssi": 44.6627,
          "valid": true
        }
      ],
      "device_info": {
        "device_name": "laser",
        "max_angle": 90,
        "max_range": 30,
        "min_angle": -90,
        "pub_step": 0.5,
        "real_step": 0.5,
        "scan_freq": 30
      },
      "header": {
        "data_nsec": "888484363086750",
        "frame_id": "PepperlR2000-HD-TCP",
        "pub_nsec": "888484363087000"
      },
      "install_info": {
        "upside": true,
        "x": 0.3386,
        "z": 0.229
      },
      "use_forLoc": true
    }
  ],
  "ret_code": 0
}
```
