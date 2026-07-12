# Cancel Navigation

> Source: https://seer-group.feishu.cn/wiki/ZqzRwWJi7iO1nzkOLiUcyQ5fn7b (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Navigation API

## Request

- **API number**: 3003 (0x0BBB)
- **Name**: robot_task_cancel_req
- **Description**: Cancel navigation
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 0B BB 00 00 00 00 00 00
```

## Response

- **API number**: 13003 (0x32CB)
- **Name**: robot_task_cancel_res
- **Description**: Response of cancel navigation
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
5A 01 00 01 00 00 00 0E 32 CB 0B BB 00 00 00 00
// {"ret_code":0}
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
