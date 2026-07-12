# Query Station Information of Currently Loaded Map

> Source: https://seer-group.feishu.cn/wiki/WYwQwzIJFi9A88kRyoGchPuYnzg (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **API number**: 1301 (0x0515)
- **Name**: robot_status_station_res
- **Description**: Station information of currently loaded map inquiry
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 05 15 00 00 00 00 00 00
```

## Response

- **API number**: 11301 (0x2C25)
- **Name**: robot_status_station_res
- **Description**: Response of station information of currently loaded map inquiry
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| stations | array[object] | Station array, if there are no stations in the map, it will be an empty array, see object form below | YES |
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

The form of object in the following:

```json
{
    "id": "LM1",        // station id
    "type": "LocationMark", // Station type: LocationMark, ChargePoint ...
    "x": 1.23,          // The x coordinate (m) of the station in the world coordinate system
    "y": 4.56,          // The y coordinate (m) of the station in the world coordinate system
    "r": 1.57,          // The orientation angle (rad) of the station in the world coordinate system
    "desc": "xxxxx"     // Remarks of the station, if it is Chinese, it is Unicode encoding, such as: \u5907\u6ce8
}
```

### Response Example

```json
{
  "stations": [
    {
      "id": "LM1",
      "type": "LocationMark",
      "x": 1.23,
      "y": 4.56,
      "r": 1.57,
      "desc": "xxxxx"
    },
    {
      "id": "LM2",
      "type": "LocationMark",
      "x": -1.23,
      "y": 4.56,
      "r": 3.14,
      "desc": ""
    },
    {
      "id": "CP1",
      "type": "ChargePoint",
      "x": -1.23,
      "y": -4.56,
      "r": 0,
      "desc": ""
    }
  ],
  "ret_code": 0
}
```
