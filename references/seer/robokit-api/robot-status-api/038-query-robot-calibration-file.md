# Query Robot Calibration File

> Source: https://seer-group.feishu.cn/wiki/LE1twTH6CiPYYCkYNzqcJtvBnyf (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Code**: 1511
- **Name**: ROBOT_STATUS_CALIB_DATA_REQ
- **Description**: Query robot calibration files.
- **JSON data area**: None

## Response

- **Code**: 11511
- **Name**: ROBOT_STATUS_CALIB_DATA_RES
- **Description**: Query the response of the robot calibration file
- **JSON data area**: Calibrate the content of the file, and its format may change with the version.
