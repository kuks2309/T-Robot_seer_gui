# Roller (belt) Inverse Left and Right

> Source: https://seer-group.feishu.cn/wiki/Bwt3w4scIiAfMXk4pqNcJ5BDnmc (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

> Note: After using this command to set the inverse, the left and right logic of the roller will be inversed, that is, the left load becomes the right load, and the right load becomes the left load.

## Request

- **API number**: 6068 (0x17B4)
- **Name**: robot_other_roller_left_right_inverse_req
- **Description**: Roller (belt) inverse left and right
- **JSON data area**: See table below.

| Field name | Type | Description | Whether Default |
|---|---|---|---|
| inverse | boolean | Whether to inverse, true = inverse, false = not inverse (ie return to normal) | NO |

### Request Example

```
5A 01 00 01 00 00 00 10 17 B4 00 00 00 00 00 00
```

```json
{"inverse":true}
```

```
// roller (belt) inverse left and right
7B 22 69 6E 76 65 72 73 65 22 3A 74 72 75 65 7D
```

## Response

- **API number**: 16068 (0x3EC4)
- **Name**: robot_other_roller_left_right_inverse_res
- **Description**: Response of roller (belt) inverse left and right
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
5A 01 00 01 00 00 00 0E 3E C4 17 B4 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
