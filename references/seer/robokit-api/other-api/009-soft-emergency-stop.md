# Soft Emergency Stop

> Source: https://seer-group.feishu.cn/wiki/SppJwfpdQi4aVhkzSylc0F33nGe (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

> Note: This API is used to control whether the robot controller outputs an emergency stop signal through software.

## Request

- **Number**: 6004 (0x1774)
- **Name**: robot_other_softemc_req
- **Description**: Soft Emergency Stop
- **JSON Data Area**: See the table below

| Field Name | Type | Description | Can be defaulted |
|---|---|---|---|
| status | boolean | true means outputting an emergency stop, false means not outputting an emergency stop | No |

### Request Example

```
5A 01 00 01 00 00 00 0F 17 74 00 00 00 00 00 00
```

```json
{"status":true}
```

```
// After serialization, the hex is:
7B 22 73 74 61 74 75 73 22 3A 74 72 75 65 7D
```

## Response

- **Number**: 16004 (0x3E84)
- **Name**: robot_other_softemc_res
- **Description**: Response of Soft Emergency Stop
- **JSON Data Area**: See the table below

| Field Name | Type | Description | Can be defaulted |
|---|---|---|---|
| ret_code | number | API Error Code | Yes |
| create_on | string | API Upload Timestamp | Yes |
| err_msg | string | Error Message | Yes |

### Response Example

```json
{
  "ret_code": 0
}
```

```
5A 01 00 01 00 00 00 0E 3E 84 17 74 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
