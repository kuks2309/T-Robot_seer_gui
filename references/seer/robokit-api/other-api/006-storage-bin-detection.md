# Storage Bin Detection

> Source: https://seer-group.feishu.cn/wiki/OSQIwcBiHivYGqklSI3cGJcwnhh (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

## Request

- **Code**: 6901
- **Name**: robot_other_bin_detect_req
- **Description**: Trigger a storage bin detection
- **JSON data area**: as follows

| Field name | Type | Description | Can default |
|---|---|---|---|
| seq | number | Timestamp /uuid | No |

### Request Example

```json
{
  "seq": 26446717
}
```

> Note: This feature will actually store the storage bin monitoring results and publish Message_Bin.

## Response

- **Code**: 16901
- **Name**: robot_other_bin_detect_res
- **Description**: Storage bin checks whether the service is called correctly
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| ret_code | number | API error code | Yes |
| create_on | string | API upload timestamp | Yes |
| err_msg | string | Error message | Yes |

### Response Example

```json
{
  "ret_code": 0
}
```
