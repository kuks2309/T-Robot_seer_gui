# Clear the specified navigation path based on the task ID

> Source: https://seer-group.feishu.cn/wiki/K0zhw2sDTiJ5gmktRiLcheocnlb (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Navigation API

3.3.5.76 < rbk

Clear the site sequence issued by task_id in the specified path navigation 3066. Tasks after task_id (excluding task_id) will be cancelled, and the robot will complete the movement task of task_id, but will not execute the point action of task_id

## Request

- **Number**: 3068 (0x0BFC)
- **Name**: robot_task_safeclearmovements_req
- **Description**: Clear the specified navigation path based on the task ID
- **JSON Data Area**: See the table below

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| task_id | string | Task ID in 3066 API | No |

> Note: If task_id is empty or does not exist, the robot will not respond.

### Request Example

```json
{
  "task_id": "12344321"
}
```

## Response

- **Number**: 13068 (0x330C)
- **Name**: robot_task_safeclearmovements_res
- **Description**: Clear the response of the specified navigation path based on the task ID
- **JSON Data Area**: See the table below

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| ret_code | number | API Error Code | Yes |
| create_on | string | API Upload Timestamp | Yes |
| err_msg | string | Error Message | Yes |

### Response Example

```json
{
  "ret_code": 0
}
```

```
5A 01 00 01 00 00 00 00 0B FB 00 00 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
