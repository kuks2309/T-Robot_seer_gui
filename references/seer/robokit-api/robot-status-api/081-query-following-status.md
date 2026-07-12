# Query following status

> Source: https://seer-group.feishu.cn/wiki/YLMgwdVaLij0LkkW690ce7W0npc (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Number**: 1024 (0x0400)
- **Name**: robot_status_followw_req
- **Description**: Query follow status
- **JSON Data Area**: None

### Request Example

```
5A 01 00 00 00 00 00 00 04 00 04 00 00 00 00 00
```

## Response

- **Number**: 11024 (0x2B10)
- **Name**: robot_status_follow_res
- **Description**: Response for querying calibration status
- **JSON Data Area**: See the table below

| Field Name | Type | Description | Defaultable |
|---|---|---|---|
| target_x | number | The x-coordinate of the target | No |
| target_y | number | The y-coordinate of the target | No |
| tracking_status | number | Following status | No |

### Response Example

```json
{
    "create_on": "2025-09-26T14:27:34.713+0800",
    "ret_code": 0,
    "target_x": 0,
    "target_y": 0,
    "tracking_status": 0
}
```
