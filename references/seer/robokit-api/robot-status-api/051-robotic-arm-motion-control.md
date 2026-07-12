# Robotic Arm Motion Control

> Source: https://seer-group.feishu.cn/wiki/WLsawoGp3iJXnOktKuhc7xaXnXd (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Code**: 1673 (0x0689)
- **Name**: robot_status_armmove_req
- **Description**: Robotic arm motion control
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| type | string | Manipulator control type:<br>Stop = stop<br>Pause = pause<br>Resume = continue<br>move_to_saved_point = Back to save pose<br>J1+ = Control the forward movement of the arm base<br>J1- = Control the negative movement of the arm base<br>J2+ = Control forward movement of arms and shoulders<br>J2- = Control arm shoulder movement<br>J3+ = Control the forward movement of the arm elbow<br>J3- = Control the negative movement of the arm elbow<br>J4+ = Control the forward movement of the arm and wrist 1<br>J4- = Control arm wrist 1 negative movement<br>J5+ = Control the forward movement of the arm and wrist 2<br>J5- = Control arm wrist 2 negative movement<br>J6+ = Control arm and wrist 3 forward movement<br>J6- = Control arm wrist 3 negative movement<br>X+ = control the arm to move forward along the end X-axis<br>X- = Control arm moves negatively along the end X-axis<br>Y+ = control the arm to move forward along the end Y-axis<br>Y- = Control arm moves negatively along the end Y-axis<br>Z+ = Control the arm to move forward along the end Z-axis<br>Z- = Control arm moves negatively along the end Z-axis<br>RX+ = Control arm to rotate clockwise along the end X axis<br>RX- = Control arm rotates counterclockwise along the end X axis<br>RY+ = Control the arm to rotate clockwise along the end Y-axis<br>RY- = Control arm rotates counterclockwise along the end Y-axis<br>RZ+ = Control arm rotates clockwise along the end Z-axis<br>RZ- = Control arm rotates counterclockwise along the end Z-axis<br>Jog_Stop = Cancel control of robotic arm movement<br>set_speed_slider = Set Arm Running Rate Slider | No |
| value | double | The speed of the robot arm movement only supports [0.02,1] and double types. It only takes effect when the type is set_speed_slider. | |

### Request Example

Suspend robotic arm

```json
{
    "type": "pause"
}
```

Set the manipulator motion rate

```json
{
    "value":0.4,
    "type":"set_speed_slider"
}
```

## Response

- **Code**: 11673 (0x2D99)
- **Name**: robot_status_armmove_res
- **Description**: Response of robot arm motion control
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| ret_code | number | API error code | Yes |
| create_on | string | API upload timestamp | Yes |
| err_msg | string | Error message | Yes |
