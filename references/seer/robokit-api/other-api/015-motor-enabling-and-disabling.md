# Motor Enabling and Disabling

> Source: https://seer-group.feishu.cn/wiki/DGhdwwAIBiM8nZkPBjKcF3CPnOb (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

## Request

- **API number**: 6201 (0x1839)
- **Name**: robot_other_set_motor_enable_req
- **Description**: Motor enabling and disabling
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| motor_name | string | Motor name | NO |
| enable | boolean | true=enable; false=disable | NO |

### Request Example

```
5A 01 00 01 00 00 00 26 18 39 00 00 00 00 00 00
```

```json
// disable motor1:
{"motor_name":"motor1","enable":false}
```

```
// After serialization, the hex is:
7B 22 6D 6F 74 6F 72 5F 6E 61 6D 65 22 3A 22 6D 
6F 74 6F 72 31 22 2C 22 65 6E 61 62 6C 65 22 3A 
66 61 6C 73 65 7D
```

## Response

- **API number**: 16201 (0x3F49)
- **Name**: robot_other_set_motor_enable_res
- **Description**: Response of motor enabling and disabling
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
5A 01 00 01 00 00 00 0E 3F 49 18 39 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
