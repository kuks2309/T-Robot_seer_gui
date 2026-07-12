# Set Relay

> Source: https://seer-group.feishu.cn/wiki/Y3rAwyWUJiYai8k0FP8cgMN1ntS (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

> Note: This API is used to set the relay status on the robot controller. (Currently only the SRC2000 controller has this interface)

## Request

- **Code**: 6003 (0x1773)
- **Name**: robot_other_setrelay_req
- **Description**: Set up relay
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| status | boolean | True for relay engagement, false for relay disconnection | No |

### Request Example

```
5A 01 00 01 00 00 00 0F 17 73 00 00 00 00 00 00
```

```json
{"status":true}
```

```
//Set the relay to engage
//After serialization, the hexadecimal is:
7B 22 73 74 61 74 75 73 22 3A 74 72 75 65 7D
```

## Response

- **Code**: 16003 (0x3E83)
- **Name**: robot_other_setrelay_res
- **Description**: Set the response of the relay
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

```
5A 01 00 01 00 00 00 0E 3E 83 17 73 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
