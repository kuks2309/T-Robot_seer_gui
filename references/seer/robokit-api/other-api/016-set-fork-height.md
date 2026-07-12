# Set Fork Height

> Source: https://seer-group.feishu.cn/wiki/HJVfw19YHidr4CkDuhsczTj7nmu (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

> Note: This API is used to set the height of the fork of the forklift. This command will return immediately, so you need to query the fork_height_in_place in the 1028 or 1100 command to check whether the fork is in place.

## Request

- **API number**: 6040 (0x1798)
- **Name**: robot_other_set_fork_height_req
- **Description**: Set fork height.
- **JSON data area**: See table below.

> Warning: Roller movement instruction is not accepted during robot movement.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| height | number | Fork height, unit: m<br>For pallet track: 1 = Rise; 0 = fall | NO |

### Request Example

```
5A 01 00 01 00 00 00 0E 17 98 00 00 00 00 00 00
```

```json
{"height":1.2}
```

```
// After serialization, the hex is:
7B 22 68 65 69 67 68 74 22 3A 31 2E 32 7D
```

## Response

- **API number**: 16040 (0x3EA8)
- **Name**: robot_other_set_fork_height_res
- **Description**: Response of setting fork height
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
5A 01 00 01 00 00 00 0E 3E A8 17 98 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
