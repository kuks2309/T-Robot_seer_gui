# Query Robot Encoder Status

> Source: https://seer-group.feishu.cn/wiki/RH0SwaDYSiEmTQkDgPMcBo99nSh (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **API number**: 1018 (0x03FA)
- **Name**: robot_status_encoder_req
- **Description**: Robot encoder status inquiry
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 03 FA 00 00 00 00 00 00
```

## Response

- **API number**: 11018 (0x2B0A)
- **Name**: robot_status_encoder_res
- **Description**: Response of robot encoder status inquiry
- **JSON data area**: See table below

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| encoder | array[int] | Encoder pulse value<br>Abandoned; It has changed to motor_encoder. | YES |
| motor_encoder | array[object] | The queried motor encoder, including the motor name and encoder pulse value. | YES |
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

### Response Example

```json
{
  "encoder": [],
  "motor_encoder": [],
  "ret_code": 0
}
```
