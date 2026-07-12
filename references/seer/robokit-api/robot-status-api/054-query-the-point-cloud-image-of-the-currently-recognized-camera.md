# Query the Point Cloud Image of the Currently Recognized Camera

> Source: https://seer-group.feishu.cn/wiki/GXafwUtSRitEg9kJ7zdcyRfBn2b (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Code**: 1675 (0x068B)
- **Name**: robot_status_cloudprojection_req
- **Description**: Query the point cloud image of the current recognized camera
- **JSON data area**: see below

1. Request template

| Field name | Type | Description | Can default |
|---|---|---|---|
| type | string | Request type, "getImage" when requested | No |
| fileName | string | Image file name | No |

2. Set the user to draw a polygon template (only one polygon).

| Field name | Type | Description | Can default |
|---|---|---|---|
| type | string | Request type, set to "setPoints" | No |
| points | json | Coordinates of polygon points | No |
| fileName | string | Image file name | No |

### Request Example

```json
// request template
{
  "type":"getImage"
  "fileName":"pallet/p0001.pallet"
}

// set user drawing polygon template (only one polygon)
{
  "type":"setPoints"
  "points":[
    {"x":"0","y":"1"}, {"x":"0","y":"1"}, {"x":"0","y":"1"}
  ]
  "fileName":"pallet/p0001.pallet"
}
```

## Response

- **Code**: 11675 (0x2D98)
- **Name**: robot_status_cloudprojection_res
- **Description**: Query the response of the current point cloud image of the recognized camera
- **JSON data area**: see below

1. Request failed

| Field name | Type | Description | Can default |
|---|---|---|---|
| ret_code | number | API error code | Yes |
| create_on | string | API upload timestamp | Yes |
| err_msg | string | Error message | Yes |

2. getImage request successful

| Field name | Type | Description | Can default |
|---|---|---|---|
| type | string | Request type | No |
| imageBase64 | string | Base64 string encoded image | No |
| fileName | string | Image file name | No |

3. setPoints request successfully returns a base64 string-encoded image

### Response Example

```json
//Request Failed, Function Return Value is Null
{
  "create_on": "2022-10-31T15:55:42.120Z",
  "ret_code": 40111,
  "err_msg": "getCloudProjectionImg return is null"
}

//Return Template Image
{
  "type": "getImage",
  "imageBase64": "base534ehhhfdasfdas=-",
  "fileName": "pallet/p0001.pallet"
}
```
