# Query Robot Ultrasonic Status

> Source: https://seer-group.feishu.cn/wiki/HYUhwuasKi4xl7kkVaUcAKcPnwg (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **API number**: 1016 (0x03F8)
- **Name**: robot_status_ultrasonic_req
- **Description**: Robot ultrasonic status inquiry
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 03 F8 00 00 00 00 00 00
```

## Response

- **API number**: 11016 (0x2B08)
- **Name**: robot_status_ultrasonic_res
- **Description**: Response of robot ultrasonic status inquiry
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| ultrasonic_nodes | array[object] | Ultrasonic data, see below for data examples | YES |
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

object form is as follows:

```json
{
    "id": 0,      // ultrasonic node ID
    "dist": 0.2,  // the distance that the ultrasonic detected(Unit:m)
    "valid": true // valid or not
}
```

After obtaining id and dist, it needs to be converted into values in the world coordinate system according to the corresponding ultrasound configuration in the model file.

### Response Example

The following is the data of five ultrasound nodes:

```json
{
  "ultrasonic_nodes": [
    {
      "id": 0,
      "dist": 0.1,
      "valid": true
    },
    {
      "id": 1,
      "dist": 0.12,
      "valid": true
    },
    {
      "id": 2,
      "dist": 0.14,
      "valid": false
    },
    {
      "id": 3,
      "dist": 0.16,
      "valid": true
    },
    {
      "id": 4,
      "dist": 0.03,
      "valid": false
    }
  ]
}
```

For the ease of reading, the JSON data here is in an expanded form. In practice, the JSON data area is compact in order to reduce the data flow, and there will be no extra spaces and line breaks. The same applies to the following text.
