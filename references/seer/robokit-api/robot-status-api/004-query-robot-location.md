# Query robot location

> Source: https://seer-group.feishu.cn/wiki/RUyuwbFCYilWh9k3j4xc4FEhnIg (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

The coordinate of the robot in the world coordinate system.

## Request

- **API number**: 1004 (0x03EC)
- **Name**: robot_status_loc_req
- **Description**: Robot location inquiry
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 03 EC 00 00 00 00 00 00
```

## Response

- **API number**: 11004 (0x2AFC)
- **Name**: robot_status_loc_res
- **Description**: Response of robot location inquiry.
- **JSON data area**: See table below

If there is a key-value in the JSON Object which is not mentioned in the API response data area, you can ignore it directly, which also applies for the following content.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| x | number | The x coordinate of the robot, unit: m | YES |
| y | number | The y coordinate of the robot, unit: m | YES |
| angle | number | The angle coordinate of the robot, unit: rad | YES |
| confidence | number | Confidence of robot's localization, range [0, 1] | YES |
| current_station | string | The id of the station closest to the robot (It's a strict judgment that the robot has to be very close to a certain station, the distance can be modified by configuring a parameter named CurrentPointDist, which the default is 0.3m. The field is null if the distance between the robot and all stations is greater than this. If you want to get the last station that completed a task, get the last element in finished_path array).<br>(An embedded image on the original page could not be exported; viewable only in Feishu Docs.)<br>Note: In the example above, current_station will return 3 when the robot moves from AP1 to AP2, and close to AP3. | YES |
| last_station | string | id of the previous station where the robot is located. | YES |
| loc_method | number | 0 = Natural Contour Localization<br>1 = Reflective Pole Localization<br>2 = QR Code Localization<br>3 = Odometry Mode<br>4 = 3D Localization<br>5 = Sky Code Localization<br>6 = Feature-Based Localization<br>7 = 3D Feature-Based Localization<br>8 = 3D KF Localization | |
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

### Response Example

```json
{
  "angle": -0.0064,
  "confidence": 0.637,
  "x": 3.5069,
  "y": 0.0687,
  "current_station": "LM1",
  "last_station": "LM2"
}
```
