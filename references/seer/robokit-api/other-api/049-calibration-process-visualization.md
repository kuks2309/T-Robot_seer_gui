# Calibration Process Visualization

> Source: https://seer-group.feishu.cn/wiki/NUBQwHas3iDw6Jk9GuOcdVWXnXb (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

## Request

- **Code**: 6115 (0x17E3)
- **Name**: robot_other_calib_allinone2_req
- **Description**: Calibration process visualization
- **JSON data area**: defined by plugin

| Field name | Type | Description | Can default |
|---|---|---|---|
|  | string | JSON string, according to the definition of the calibration plugin. | No |
| File binary data | File binary data | File binary data. | Yes |

> Note that this API data is divided into two parts: json data area and file binary data area. The two types of data need to be tightly arranged. The arrangement order is: json data + file binary area. In this case, the data area length in the header is json data length + file binary data length. The second and third bits in the internal use area in the header need to be set to the length of the json data area.
> Header details can be seen here, where the internal use area has 6 digits, starting from 0.
> For example, refer to the python request example in the Upload the Robot File.

### Request Example

(See above)

## Response

- **Code**: 16115 (0x3EF3)
- **Name**: robot_other_calib_allinone2_res
- **Description**: Calibration process visualized response.
- **Data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
|  | string | Return the received request json, the specific fields are defined by the plugin. | No |
| File binary data | File binary data | File binary data. | Yes |

> Note that this API data is divided into two parts: json data area and file binary data area. The two types of data are closely arranged. The arrangement order is: json data + file binary area. In this case, the data area length in the header is the length of json data + file binary data. The second and third bits in the internal use area in the header are the length of the json data area.
> Header details can be seen here, where the internal use area has 6 digits, starting from 0.

## Additional Mechanism

When the network plug-in subscribes to the Message_CalibrationData message, the requestor will continue to receive responses, the message number is 17001, the JSON area is empty, and the data area is a serialized Message_CalibrationData message.
