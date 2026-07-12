# Designated Path Navigation

> Source: https://seer-group.feishu.cn/wiki/MBx2wprM6inmd5kZpllcWTqynCc (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Navigation API

The designated path navigation is to send a set of station sequences to the robot, and the robot will navigate according to this sequence (no longer planning its own path), without stopping at intermediate sites.

> Note:
> 1. Robokit 3.3 and above must contain three elements: source_id represents the start of the route, id represents the end of the route, and task_id represents the unique number of the task.
> 2. source_id and id must have a direct connection between the route, can not jump point, otherwise the robot will report an error.
> 3. ID If not SELF_POSITION, source_id cannot be SELF_POSITION.
> 4. ID and source_id can be both SELF_POSITION.
> 5. This API requires a mandatory task_id.
> 6. task_id cannot be repeated.
> 7. If the current robot is performing a task, the new task will be automatically appended to the current task. If the current task fails or is cancelled, the new task will also be cancelled. If the current task is completed, the new task will be executed in the order it was received.
> 8. Specified path navigation also supports navigation tasks with operation, execute scripts, see Path Navigation.
> 9. If the robot performs a specified path navigation task and appends a new task, the route of the new task and the route of the last task are not connected (for example, the end point of the path of the last task and the starting point of the path of the new task are not the same point), but jump. If the jump distance is greater than OutPathDist, it will cause an error outside the route, otherwise it will directly navigate to a disconnected route.

## Request

- **Code**: 3066 (0x0BFA)
- **Name**: robot_task_gotargetlist_req
- **Description**: Designated path navigation
- **JSON data area**: see request example

Reference path navigation 3051, where task_id, id, source_id are required fields and cannot be omitted.

> Note: Usually this api needs to cooperate with the Robot Task Status Package Inquiry, to query the current robot to point status

### Request Example

```json
// The robot goes from LM1 -> LM2 -> AP1 (then executes JackHeight)
{
  "move_task_list": [
    {
      "id": "LM2",
      "source_id": "LM1",
      "task_id": "12344321"
    },
    {
      "id": "AP1",
      "source_id": "LM2",
      "task_id": "12344322",
      "operation": "JackHeight",
      "jack_height": 0.2
    }
  ]
}
```

## Response

- **Code**: 13066 (0x330A)
- **Name**: robot_task_gotargetlist_res
- **Description**: Response to designated path navigation
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| ret_code | number | API error code. | Yes |
| create_on | string | API upload timestamp. | Yes |
| err_msg | string | Error message. | Yes |

### Response Example

```json
{
  "ret_code": 0
}
```

```
5A 01 00 01 00 00 00 0E 33 0A 0B FA 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
