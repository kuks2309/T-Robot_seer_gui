# Calculate Coordinate Transformation of Robotic Arms

> Source: https://seer-group.feishu.cn/wiki/IUNZwGojUiCy4XkYzsScgstPnjQ (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Code**: 1670 (0x0686)
- **Name**: robot_status_armcalculate_req
- **Description**: Calculate the coordinate transformation of the robotic arm.
- **JSON data area**: See table below.

| Field name | Type | Description | Can default |
|---|---|---|---|
| type | string | Robot arm conversion type:<br>transform = ComputTrans<br>mark2Base = ComputMarkToBase<br>visionTrans = ComputeVisionTrans<br>UserFrameCalib = ComputUserFrame<br>GenMultiBinPoint = ComputeMultiBinPoint<br>Get information type:<br>getMessage = Get common JSON information | No |

### Request Example

```json
{
    "type": "transform"
}
```

## Response

- **Code**: 11670 (0x2D96)
- **Name**: robot_status_armmove_res
- **Description**: Response to calculate the coordinate transformation of the robotic arm.
- **JSON data area**: See table below.

| Field name | Type | Description | Can default |
|---|---|---|---|
| type | string | Robot arm conversion type:<br>transform = ComputTrans<br>mark2Base = ComputMarkToBase<br>visionTrans = ComputeVisionTrans<br>Get information type:<br>getMessage = Get common JSON information | No |
| data | string | Conversion result | No |
| ret_code | number | API error code | Yes |
| create_on | string | API upload timestamp | Yes |
| err_msg | string | Error message | Yes |
