# Query the status of the fork (forklift)

> Source: https://seer-group.feishu.cn/wiki/JMUOwR3Api49odkcwdVcmgn1nLe (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

> Only meaningful for robots with forks

## Request

- **Number**: 1028 (0x0404)
- **Name**: robot_status_fork_req
- **Description**: Query the status of the fork (forklift)
- **JSON Data Area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 04 04 00 00 00 00 00 00
```

## Response

- **Number**: 11028 (0x2B14)
- **Name**: robot_status_fork_res
- **Description**: Response for querying the status of the fork (forklift)
- **JSON Data Area**: See the table below

| Field Name | Type | Description | Defaultable |
|---|---|---|---|
| fork_height | number | Fork height, unit: m | Yes |
| fork_height_in_place | boolean | Is the fork height in place? true = in place, false = not in place (Deprecated, currently this bit changes with the robot's task status; it is true when the robot's task status is completed, and false when the robot is in motion) | Yes |
| fork_auto_flag | boolean | Forklift control mode (switched via physical buttons on the forklift), true = automatic control (controller control), false = manual control (steering wheel driving) | Yes |
| forward_val | number | Forward and backward travel distance of the fork, unit: m | Yes |
| forward_in_place | boolean | Whether the fork forward and backward movement is in place, true = in place, false = not in place | Yes |
| fork_pressure_actual | number | Forklift fork weighing data, unit: kg | Yes |
| ret_code | number | API Error Code | Yes |
| create_on | string | API Upload Timestamp | Yes |
| err_msg | string | Error Message | Yes |

### Response Example

```json
{
  "fork_auto_flag": true,
  "fork_height": 0,
  "fork_height_in_place": false,
  "fork_pressure_actual": 0.0,
  "forward_in_place": false,
  "forward_val": 0,
  "ret_code": 0
}
```
