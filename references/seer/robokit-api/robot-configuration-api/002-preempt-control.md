# Preempt Control

> Source: https://seer-group.feishu.cn/wiki/A1uZwQLqdizG3qk0NKYcZjF2nGd (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

> Note: Preempt control

## Request

- **API number**: 4005 (0x0FA5)
- **Name**: robot_config_lock_req
- **Description**: Preempt control
- **JSON data area**: See table below.

| Field name | Type | Description | Whether Default |
|---|---|---|---|
| nick_name | string | Control preemptor name | NO |

### Request Example

```json
{"nick_name":"srd-seer-mizhan"}
// preemptor name is srd-seer-mizhan
```

```
5A 01 00 01 00 00 00 1F 0F A5 00 00 00 00 00 00
7B 22 6E 69 63 6B 5F 6E 61 6D 65 22 3A 22 73 72
64 2D 73 65 65 72 2D 6D 69 7A 68 61 6E 22 7D
```

## Response

- **API number**: 14005 (0x36B5)
- **Name**: robot_config_lock_res
- **Description**: Response of preempt control
- **JSON data area**: See table below

| Field name | Type | Description | Whether default |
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
5A 01 00 01 00 00 00 0E 36 B5 0F A5 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
