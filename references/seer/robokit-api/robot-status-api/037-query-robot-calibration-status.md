# Query Robot Calibration Status

> Source: https://seer-group.feishu.cn/wiki/VWpWwgiNGiqFFxkmFS6cu4zfngg (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Code**: 1510
- **Name**: ROBOT_STATUS_CALIB_STATUS_REQ
- **Description**: Query the calibration status of the robot
- **JSON data area**: None

## Response

- **Code**: 11510
- **Name**: ROBOT_STATUS_CALIB_STATUS_RES
- **Description**: Response to query robot calibration status
- **JSON data area**: see below

```json
{
    "calib_status":{
        "status":1,  // 0: None 1: Calibration in progress 2: Calibration successful 3: Calibration failed
        "desc":"laser1"
    }
}
```
