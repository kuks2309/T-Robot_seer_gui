# Query Robot Area Status

> Source: https://seer-group.feishu.cn/wiki/BZuuwh202ieZT7kbfJmcaX5UnPe (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **API number**: 1011 (0x03F3)
- **Name**: robot_status_area_req
- **Description**: Robot area status inquiry
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 03 F3 00 00 00 00 00 00
```

## Response

- **API number**: 11011 (0x2B03)
- **Name**: robot_status_area_res
- **Description**: Response of robot area status inquiry
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| area_ids | array[string] | The array of the IDs of area where the robot is located (Since the areas on the map can overlap, the robot may be in multiple areas at the same time.), and the array may be empty. | YES |
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

### Response Example

The following shows that the robot is currently in the area with id numbers "1" and "2"

```json
{
  "area_ids": [
    "1",
    "2"
  ]
}
```
