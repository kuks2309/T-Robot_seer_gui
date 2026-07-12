# Configure Ultrasonic

> Source: https://seer-group.feishu.cn/wiki/GzLDwZkQ6inXnckqlmYcZPygnmc (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

## Request

- **API number**: 4130 (0x1022)
- **Name**: robot_config_ultrasonic_req
- **Description**: Configure ultrasonic.
- **JSON data area**: See table below.

> Note: Configure whether the ultrasonic of a certain ID is enabled.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| id | number | ID of ultrasonic | NO |
| valid | boolean | Whether to enable, false = disable, true = enable | NO |

### Request Example

```
5A 01 00 01 00 00 00 16 10 22 00 00 00 00 00 00
```

```json
{"id":0,"valid":false}
```

```
// The hexadecimal after serialization is:
7B 22 69 64 22 3A 30 2C 22 76 61 6C 69 64 22 3A
66 61 6C 73 65 7D
```

## Response

- **API number**: 14130 (0x3732)
- **Name**: robot_config_ultrasonic_res
- **Description**: Response of configuring ultrasonic
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

### Response Example

```json
{
  "ret_code": 0
}
```

```
5A 01 00 01 00 00 00 0E 37 32 10 22 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
