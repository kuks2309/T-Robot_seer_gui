# Roller (belt) Front Roll

> Source: https://seer-group.feishu.cn/wiki/SC5vwVJpwigeDvk5vTHcEQpvnVd (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

> Note: When rolling, both sides of the baffle are down.

> Note: The command will return immediately, so you need to check whether the loading is completed by the roller_state in the 1029 or 1100 command. Rolling will not fail due to timeout, and the roller will keep rolling until receiving a new command.

> Warning: Roller motion commands are not accepted during robot movement.

## Request

- **API number**: 6051 (0x17A3)
- **Name**: robot_other_roller_front_roll_req
- **Description**: Roller (belt) rolls forward.
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 17 A3 00 00 00 00 00 00
```

## Response

- **API number**: 16051 (0x3EB3)
- **Name**: robot_other_roller_front_roll_res
- **Description**: Response of roller (belt) front roll
- **JSON data area**: See table below.

| Field name | Type | Description | Whether default |
|---|---|---|---|
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | error message | YES |

### Response Example

```json
{
  "ret_code": 0
}
```

```
5A 01 00 01 00 00 00 0E 3E B3 17 A3 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
