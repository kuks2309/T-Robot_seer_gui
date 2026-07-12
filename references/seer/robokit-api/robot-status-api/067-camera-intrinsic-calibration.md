# Camera intrinsic calibration

> Source: https://seer-group.feishu.cn/wiki/KmVUw41THizUuGkMQvjcOzy2nPd (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Number**: 1906 (0x0772)
- **Name**: robot_status_get_param_for_calib
- **Description**: Camera intrinsic calibration
- **JSON Data Area**: See the table below

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| type | string | Action type, defined according to recognition | No |

### Request Example

```json
{
  "type": "start_img"
}
```

## Response

- **Number**: 11906 (0x2E08)
- **Name**: robot_status_get_param_for_calib_res
- **Description**: Response of camera intrinsic calibration
- **JSON Data Area**: See below

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| ret_code | number | API Error Code | Yes |
| create_on | string | API Upload Timestamp | Yes |
| err_msg | string | Error Message | Yes |

When type is start_img or start_board_msg, rbk will subscribe to the Message_CalibProperty message of the recognition plugin, and will actively upload each frame of the message to the requesting port upon receipt, until a request with type stop_img or stop_board_msg is received.

The actively uploaded message has a message number of 17003, and its content is the serialized Message_CalibProperty.

### Response Example

```json
{
  "create_on": "2022-11-07T13:24:42.222Z",
  "ret_code": 0
}
```
