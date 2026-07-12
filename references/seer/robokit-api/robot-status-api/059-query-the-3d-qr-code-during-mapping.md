# Query the 3D QR code during mapping

> Source: https://seer-group.feishu.cn/wiki/S6yew7KDqiXGOxkztVwcHZBAnFg (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

Under Development >3.4.4

## Request

- **Number**: 1665 (0x0681)
- **Name**: robot_status_3dtag_req
- **Description**: Query the 3D QR code during mapping
- **JSON Data Area**: See the table below

| Field Name | Type | Description | Can be defaulted |
|---|---|---|---|
| index | number | Starting index in the 3D QR code array | No |
| num | number | Number of queries | No |

### Request Example

Pause the robotic arm

```json
{"index":0, "num":4}
```

## Response

- **Number**: 11665 (0x2D91)
- **Name**: robot_status_3dtag_res
- **Description**: Query the response of the 3D QR code during mapping
- **JSON Data Area**: See below

The returned data is a json string of Message_Map, and the format may change.
