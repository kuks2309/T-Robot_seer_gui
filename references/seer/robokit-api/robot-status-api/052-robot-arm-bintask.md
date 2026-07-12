# Robot Arm binTask

> Source: https://seer-group.feishu.cn/wiki/SAaHwEGN9ie7CMkSnY0cJAwMnDb (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Number**: 1671 (0x0687)
- **Name**: robot_status_armtask_req
- **Description**: BinTask of the robotic arm
- **JSON Data Area**: See the table below

| Field Name | Type | Description | Can be defaulted |
|---|---|---|---|
| taskId | int | Robot Arm binTask Task ID | No |
| group | string | Robot Arm binTask Task Group Name | No |

### Request Example

```json
{
  "taskId": "0",
  "group": "group1"
}
```

## Response

- **Number**: 11671 (0x2D97)
- **Name**: robot_status_armtask_res
- **Description**: Response of the binTask of the robotic arm
- **JSON Data Area**: See the table below

| Field Name | Type | Description | Can be defaulted |
|---|---|---|---|
| ret_code | number | API Error Code | Yes |
| create_on | string | API Upload Timestamp | Yes |
| err_msg | string | Error Message | Yes |
