# Query the robot task list

> Source: https://seer-group.feishu.cn/wiki/DIQQwNjqDi2GtYkbWtHcY3aLnNe (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Number**: 1026 (0x0402)
- **Name**: robot_status_tasklist_req
- **Description**: Query the robot task list
- **JSON Data Area**: None

### Request Example

```
5A 01 00 00 00 00 00 00 04 02 04 02 00 00 00 00
```

## Response

- **Number**: 11026 (0x2B12)
- **Name**: robot_status_tasklist_res
- **Description**: Response for querying the robot task list
- **JSON Data Area**: See the table below

| Field Name | Type | Description | Defaultable |
|---|---|---|---|
| tasklist_status | json | Task List Status | No |

### Response Example

```json
{
    "create_on": "2025-09-26T14:34:23.191+0800",
    "ret_code": 0,
    "tasklist_status": {
        "actionGroupId": 0,
        "actionIds": [
        ],
        "loop": false,
        "taskId": 0,
        "taskListName": "",
        "taskListStatus": 0
    }
}
```
