# Query the brake status of the controller

> Source: https://seer-group.feishu.cn/wiki/HeicwGP9bi0X6zkd7tncFMSQnZ0 (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Number**: 1008 (0x03F0)
- **Name**: robot_status_brake_req
- **Description**: Query the brake status of the controller
- **JSON Data Area**: None

### Request Example

```
5A 01 00 00 00 00 00 00 03 F0 03 F0 00 00 00 00
```

## Response

- **Number**: 11008 (2B00)
- **Name**: robot_status_brake_res
- **Description**: Response to querying the brake status of the controller
- **JSON Data Area**: See the table below

| Field Name | Type | Description | Defaultable |
|---|---|---|---|
| barke | bool | Brake Status | No |

### Response Example

```json
{
    "brake": false,
    "create_on": "2025-09-26T11:49:15.048+0800",
    "ret_code": 0
}
```
