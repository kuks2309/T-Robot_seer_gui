# Query Fork Status

> Source: https://seer-group.feishu.cn/wiki/MLRfwZp9wimDgYkcWHycJhgFntA (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Number**: 1031 (0x0407)
- **Name**: robot_status_hook_req
- **Description**: Query fork status
- **JSON Data Area**: None

### Request Example

```
5A 01 00 00 00 00 00 00 04 07 04 07 00 00 00 00
```

## Response

- **Number**: 11031 (0x2B17)
- **Name**: robot_status_hook_res
- **Description**: Response for querying the fork status
- **JSON Data Area**: See the table below

| Field Name | Type | Description | Defaultable |
|---|---|---|---|
| hook_mode | bool | Fork mode | No |
| hook_state | number | Fork | No |
| hook_enable | bool | Whether to enable the fork | No |
| hook_error_code | number | Forklift error code | No |
| hook_isFull | bool | Is the fork loaded? | No |
| hook_angle | number | Fork angle | No |
| hook_height | number | Fork height | No |
| hook_clamping_state | bool | Fork clamping state | No |
| hook_emc | bool | Is the fork in emergency stop? | No |
| peripheral_data | json array | Peripheral status | No |

### Response Example

```json
{
    "create_on": "2025-09-26T14:44:00.755+0800",
    "hook_angle": 0,
    "hook_clamping_state": false,
    "hook_emc": false,
    "hook_enable": false,
    "hook_error_code": 0,
    "hook_height": 0,
    "hook_isFull": false,
    "hook_mode": false,
    "hook_state": 0,
    "peripheral_data": [
    ],
    "ret_code": 0
}
```
