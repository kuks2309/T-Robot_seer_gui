# Clear the Robot.cp File

> Source: https://seer-group.feishu.cn/wiki/Ipb4wn79liUw2UkM8eXciq5znVb (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

## Request

- **Code**: 4209
- **Name**: ROBOT_CONFIG_CALIB_CLEAR_ALL_REQ
- **Description**: Clear the robot.cp file
- **JSON data area**: None

## Response

- **Code**: 14209
- **Name**: ROBOT_CONFIG_CALIB_CLEAR_ALL_RES
- **Description**: Clear the response of the robot.cp file
- **JSON data area**: None

| Field name | Type | Description | Can default |
|---|---|---|---|
| ret_code | number | API error code | Yes |
| create_on | string | API upload timestamp | Yes |
| err_msg | string | Error message | Yes |
