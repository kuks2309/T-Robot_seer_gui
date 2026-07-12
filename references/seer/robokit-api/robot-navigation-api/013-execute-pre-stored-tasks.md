# Execute Pre-Stored Tasks

> Source: https://seer-group.feishu.cn/wiki/W1NAw8rIOimRZUkfNapc4MYGndd (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Navigation API

## Request

- **API number**: 3106 (0x0C22)
- **Name**: robot_tasklist_name_req
- **Description**: Execute pre-stored tasks
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| name | string | The name of the pre-stored tasks (uploaded with Roboshop) | No |

### Request Example

```json
{"name":"task_666"}
```

```
// Execute the task_666 tasklist which pre-stored in robot
5A 01 00 01 00 00 00 13 0C 22 00 00 00 00 00 00
7B 22 6E 61 6D 65 22 3A 22 74 61 73 6B 5F 36 36
36 22 7D
```

## Response

- **API number**: 13106 (0x3332)
- **Name**: robot_tasklist_name_res
- **Description**: Response of execute pre-stored tasks
- **JSON data area**: See table below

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
5A 01 00 01 00 00 00 0E 33 32 0C 22 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
