# Query Robot IMU Data

> Source: https://seer-group.feishu.cn/wiki/KYWswqoHmi3UxVkfRnecCJgTn89 (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **API number**: 1014 (0x03F6)
- **Name**: robot_status_imu_req
- **Description**: Robot IMU data inquiry
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 03 F6 00 00 00 00 00 00
```

## Response

- **API number**: 11014 (0x2B06)
- **Name**: robot_status_imu_res
- **Description**: Response of robot IMU data inquiry
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| imu_header | object | Timestamp of this frame imu data. | YES |
| yaw | number | yaw, unit: rad | YES |
| roll | number | roll, unit: rad | YES |
| pitch | number | pitch, unit: rad | YES |
| acc_x | number | Accelerometer x-axis ADC value | YES |
| acc_y | number | Accelerometer y-axis ADC value | YES |
| acc_z | number | Accelerometer z-axis ADC value | YES |
| rot_x | number | Gyroscope x-axis ADC value | YES |
| rot_y | number | Gyroscope y-axis ADC value | YES |
| rot_z | number | Gyroscope z-axis ADC value | YES |
| rot_off_x | int32 | Gyro x-axis offset ADC value | YES |
| rot_off_y | int32 | Gyro y-axis offset ADC value | YES |
| rot_off_z | int32 | Gyro z-axis offset ADC value | YES |
| QX | number | Quaternion qx | YES |
| QY | number | Quaternion qy | YES |
| QZ | number | Quaternion qz | YES |
| QW | number | Quaternion qw | YES |
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

### Response Example

```json
{
    "acc_x":0,
    "acc_y":0,
    "acc_z":0,
    "create_on":"2023-03-24T14:58:46.293+0800",
    "imu_header":{
        "data_nsec":"16704707855595",                // Timestamp of the data frame when the car is turned on, in nanoseconds
        "pub_nsec":"16704707855637",                // Timestamp of the data frame when the car is turned on, in nanoseconds
        "seq":"0"
    },
    "pitch":0,
    "qw":0,
    "qx":0,
    "qy":0,
    "qz":0,
    "ret_code":0,
    "roll":0,
    "rot_off_x":0,
    "rot_off_y":0,
    "rot_off_z":0,
    "rot_x":0,
    "rot_y":0,
    "rot_z":0,
    "yaw":-3.128697633743291
}
```
