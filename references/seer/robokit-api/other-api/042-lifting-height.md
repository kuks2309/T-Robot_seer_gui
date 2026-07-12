# Lifting Height

> Source: https://seer-group.feishu.cn/wiki/H9mawc0rri43CSkwmmYc6GUBnFh (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

> Note: This command will return immediately, so you need to query jack_state in the 1027 or 1100 command.

## Request

- **API number**: 6073 (0x17B9)
- **Name**: robot_other_jack_set_height_req
- **Description**: Jacking moves to a fixed height.
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
| --- | --- | --- | --- |
| height | number | Jack height, unit: m | NO |

### Request Example

```
5A 01 00 01 00 00 00 0E 17 B9 00 00 00 00 00 00
```

```json
{"height":0.6}
```

// After serialization, the hex is:

```
7B 22 68 65 69 67 68 74 22 3A 30 2E 36 7D
```

## Response

- **API number**: 16073 (0x3EC9)
- **Name**: robot_other_jack_set_height_res
- **Description**: Response of jack height
- **JSON data area**: See table below

| Field name | Type | Description | Whether default |
| --- | --- | --- | --- |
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
5A 01 00 01 00 00 00 0E 3E C9 17 B9 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
