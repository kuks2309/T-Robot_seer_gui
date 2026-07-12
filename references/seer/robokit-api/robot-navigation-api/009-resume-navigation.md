# Resume Navigation

> Source: https://seer-group.feishu.cn/wiki/TEXnwu2aWiw8zak3LgacSLcnndf (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Navigation API

## Request

- **API number**: 3002 (0x0BBA)
- **Name**: robot_task_resume_req
- **Description**: Resume navigation
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 0B BA 00 00 00 00 00 00
```

## Response

- **API number**: 13002 (0x32CA)
- **Name**: robot_task_resume_res
- **Description**: Response of resume navigation
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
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
5A 01 00 01 00 00 00 0E 32 CA 0B BA 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
