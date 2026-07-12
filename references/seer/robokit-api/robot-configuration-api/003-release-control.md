# Release Control

> Source: https://seer-group.feishu.cn/wiki/ObL7wCTHUiilLPkhfbDc8do6nsZ (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

> Note: You can only release the control that you have preempted, and you cannot release the control of others. If you want to gain control, you must preempt it.

## Request

- **API number**: 4006 (0x0FA6)
- **Name**: robot_config_unlock_req
- **Description**: Release control.
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 0F A6 00 00 00 00 00 00
```

## Response

- **API number**: 14006 (0x36B6)
- **Name**: robot_config_unlock_res
- **Description**: Response of releasing control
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

```
5A 01 00 01 00 00 00 0E 36 B6 0F A6 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
