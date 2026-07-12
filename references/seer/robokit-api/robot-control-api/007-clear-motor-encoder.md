# Clear Motor Encoder

> Source: https://seer-group.feishu.cn/wiki/TA2UwjmyHiOgHGkaK9ScnsRFnEP (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Control API

## Request

- **API number**: 2024 (0x07E8)
- **Name**: robot_control_clearmotorencoder_req
- **Description**: request of clearing specified motor encoder
- **JSON data area**: See table below

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| name | string | The name of the motor to be cleared | NO |

### Request Example

```
5A 01 00 00 00 00 00 0C 07 E8 00 00 00 00 00 00
```

```json
{"name":"a"}
```

```
// After serialization, the hex is:
7B 22 6E 61 6D 65 22 3A 22 61 22 7D
```

## Response

- **API number**: 12024 (0x2EF8)
- **Name**: robot_control_clearmotorencoder_res
- **Description**: response of clearing specified motor encoder
- **JSON data area**: See table below

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

### Response Example

```json
{
  "create_on": "2021-11-08T17:25:00.824Z",
  "ret_code": 0
}
```
