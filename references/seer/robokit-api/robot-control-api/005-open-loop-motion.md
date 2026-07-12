# Open Loop Motion

> Source: https://seer-group.feishu.cn/wiki/HMNSwsAcHicdvxkz24icQD94nhf (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Control API

> Controls only through vx, vy and w for multi-steering wheel.

## Request

- **API number**: 2010 (0x07DA)
- **Name**: robot_control_motion_req
- **Description**: Open loop motion (if the robot is performing navigation tasks, the navigation task will be cancelled after issuing this command)
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| vx | number | The speed of the robot in the x-axis direction in the robot coordinate system, default is 0, unit: m/s | YES |
| vy | number | The speed of the robot in the y-axis direction in the robot coordinate system, default is 0, unit: m/s | YES |
| w | number | The angular velocity of the robot in the robot coordinate system (i.e., turn clockwise to negative and counterclockwise to positive), default is 0, unit: rad/s | YES |
| steer | number | -2= back to zero, 1=15° increment, -1=15° decrement (robot coordinate system), and this value is valid only for the robots with a single steering wheel. When this field exists, it does not respond to vy and w, and vx indicates the line speed of the steering wheel. | YES |
| real_steer | number | The target rudder angle value (robot coordinate system), unit: rad; This value is only valid for robots with a single steering wheel. When this field exists, it does not respond to vy and w, and vx indicates the line speed of the steering wheel, but its priority is higher than steer. | YES |
| duration | number | The duration of the robot's open-loop speed movement, unit ms, 0 = keep the current open-loop speed movement, this parameter defaults to the value of ControlMotionDuration in the parameter configuration. | YES |

### Request Example

```
5A 01 00 01 00 00 00 13 07 DA 00 00 00 00 00 00
```

```json
{"vx":0.5,"vy":0.5}
```

```
// After serialization, the hex is:
7B 22 76 78 22 3A 30 2E 35 2C 22 76 79 22 3A 30 2E 35 7D
```

## Response

- **API number**: 12010 (0x2EEA)
- **Name**: robot_control_motion_res
- **Description**: Response of open loop motion
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

### Response Example

```json
{
  "ret_code": 0
}
```

## Parameter Configuration

| Parameter Name | Position of Parameter | Unit | Default | Minimum | Maximum | Supported versions |
|---|---|---|---|---|---|---|
| ControlMotionDuration | Parameter Configuration-Network | ms | 500 | 0 | 5000 | ~latest |

Duration of speed of open loop motion issues.

> Note: An embedded element on the original page could not be exported (viewable only in Feishu Docs).

> Note: An embedded element on the original page could not be exported (viewable only in Feishu Docs).

> Note: An embedded element on the original page could not be exported (viewable only in Feishu Docs).

> Note: An embedded element on the original page could not be exported (viewable only in Feishu Docs).

> Note: An embedded element on the original page could not be exported (viewable only in Feishu Docs).

> Note: An embedded element on the original page could not be exported (viewable only in Feishu Docs).
