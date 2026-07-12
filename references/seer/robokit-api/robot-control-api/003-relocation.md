# Relocation

> Source: https://seer-group.feishu.cn/wiki/Vy0xwZveciiztuksFTucRLHXnpf (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Control API

## Request

- **API number**: 2002 (0x07D2)
- **Name**: robot_control_reloc_req
- **Description**: Relocation
- **JSON data area**: See table below.

> Note: Not all parameters can be defaulted.

| Field name | Type | Description | Can default |
|---|---|---|---|
| isAuto | bool | Whether it is automatic relocation, when the field exists and the value is true, ignore all the following fields | Yes |
| x | number(double) | The x-coordinate in the world coordinate system, unit m. | No |
| y | number(double) | The y-coordinate in the world coordinate system, unit m. | No |
| angle | number(double) | Angle in the world coordinate system, unit rad | Yes |
| length | number(double) | Relocation area radius, unit m | Yes |
| home | bool | Relocate in RobotHome (if true, the first three parameters are invalid, and relocate from RobotHome1-5 in the Roboshop parameter configuration. If RobotHome1-5 is not configured, no action is taken. If default, it is considered false). | Yes |

### Request Example

```
5A 01 00 01 00 00 00 1C 07 D2 00 00 00 00 00 00
```

```json
{"x":10.0,"y":3.0,"angle":0}
```

```
// After serialization, the hex is:
7B 22 78 22 3A 31 30 2E 30 2C 22 79 22 3A 33 2E 30 2C 22 61 6E 67 6C 65 22 3A 30 7D
```

## Response

- **API number**: 12002 (0x2EE2)
- **Name**: robot_control_reloc_res
- **Description**: Response of Relocation
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

### Response Example

```
5A 01 00 01 00 00 00 00 2E E2 00 00 00 00 00 00
```
