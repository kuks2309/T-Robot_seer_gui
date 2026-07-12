# Set Charging Relay

> Source: https://seer-group.feishu.cn/wiki/LSLAw8D3CiCMmvkCdo8caIXhnLh (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

> Note: This API is used to set the robot charging relay state.

## Request

- **API number**: 6005 (0x1775)
- **Name**: robot_other_setchargingrelay_req
- **Description**: Set charging relay
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| status | boolean | true=the charging relay connected<br>false=the charging relay disconnected | NO |

### Request Example

```
5A 01 00 01 00 00 00 0F 17 75 00 00 00 00 00 00
```

```json
{"status":true}
```

```
// After serialization, the hex is:
7B 22 73 74 61 74 75 73 22 3A 74 72 75 65 7D
```

## Response

- **API number**: 16005 (0x3E85)
- **Name**: robot_other_setchargingrelay_res
- **Description**: Response of setting charging relay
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
5A 01 00 01 00 00 00 0E 3E 85 17 75 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
