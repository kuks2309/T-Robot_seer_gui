# Query Robot PGV Data

> Source: https://seer-group.feishu.cn/wiki/J9mwwmw9Miqge9kSVPLcykiSnwH (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

> Note: PGV means Position Guided Vision.

## Request

- **API number**: 1017 (0x03F9)
- **Name**: robot_status_pgv_req
- **Description**: Robot PGV data inquiry
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 03 F9 00 00 00 00 00 00
```

## Response

- **API number**: 11017 (0x2B09)
- **Name**: robot_status_pgv_res
- **Description**: Response of robot PGV data inquiry
- **JSON data area**: See table below

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| pgvs | array[object] | QR code identification data, see below for data examples | YES |
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

The format of object is as follows:
Mainly focusing on device_address (id of PGV device) and tag_value (data of QR code tag)

```json
{
    // id of PGV device
    "device_address": 1,
    "error_code": 0,
    "header": {
        "data_nsec": "1750000088331",
        "frame_id": "",
        "pub_nsec": "0",
        "seq": "0"
    },
    "is_DMT_detected": true,
    "is_absolute_X_pos_valid": true,
    "pgv_info": {
        "func": 1,
        "r": 0,
        "x": 0,
        "y": 0,
        "z": 0
    },
    "tag_diff_angle": 1744,
    "tag_diff_x": 256,
    "tag_diff_y": 47,
    // data of QR code tag
    "tag_value": 1,
    "warning_code": 0
}
```

### Response Example

The data for the two PGV devices is as follows:

```json
{
  "pgvs": [
    {
      "device_address": 0,
      "error_code": 0,
      "header": {
        "data_nsec": "1749997924588",
        "frame_id": "",
        "pub_nsec": "0",
        "seq": "0"
      },
      "is_DMT_detected": false,
      "is_absolute_X_pos_valid": false,
      "pgv_info": {
        "func": 1,
        "r": 0,
        "x": 0,
        "y": 0,
        "z": 0
      },
      "tag_diff_angle": 0,
      "tag_diff_x": 0,
      "tag_diff_y": 0,
      "tag_value": 0,
      "warning_code": 0
    },
    {
      "device_address": 1,
      "error_code": 0,
      "header": {
        "data_nsec": "1749997924588",
        "frame_id": "",
        "pub_nsec": "0",
        "seq": "0"
      },
      "is_DMT_detected": true,
      "is_absolute_X_pos_valid": true,
      "pgv_info": {
        "func": 2,
        "r": 0,
        "x": 0,
        "y": 0,
        "z": 0
      },
      "tag_diff_angle": 1790,
      "tag_diff_x": 54,
      "tag_diff_y": 3,
      "tag_value": 1,
      "warning_code": 0
    }
  ]
}
```

For ease of reading, the JSON data is expanded here. In practice, the JSON data area is compact in order to reduce the data flow, and there will be no extra spaces or line breaks.
