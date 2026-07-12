# Query the status of the robot task

> Source: https://seer-group.feishu.cn/wiki/G2SewpozViMG8PkhfuNcFeRnn7d (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Number**: 1110 (0x456)
- **Name**: robot_status_task_status_package_req
- **Description**: Query the status of the robot task
- **JSON Data Area**: See the table below

| Field Name | Type | Description | Defaultable |
|---|---|---|---|
| task_ids | array[string] | Specify the task_id of the task to be queried in the array.<br>If the array is empty, the response will also be empty;<br>If this field is omitted, the status of the most recently completed task and the status of all incomplete tasks of the robot will be returned. | Yes |

### Request Example

```
// Query the last completed task and all uncompleted tasks
5A 01 00 01 00 00 00 00 04 56 00 00 00 00 00 00
```

```
// Query task status with task_id SEER78909
// {"task_ids": ["SEER78909"]}
5A 01 00 01 00 00 00 1B 04 56 00 00 00 00 00 00 
7B 22 74 61 73 6B 5F 69 64 73 22 3A 20 5B 22 53 45 45 52 37 38 39 30 39 22 5D 7D
```

## Response

- **Number**: 11110 (0x2B66)
- **Name**: robot_status_task_status_package_res
- **Description**: Response for querying the status of a robot task
- **JSON Data Area**: See the table below

If there are Attribute–Value Pairs in the JSON Object of the response data area that are not mentioned in the API, they can be directly ignored without needing to concern about their meanings, and this will not be repeated below.

| Field Name | Type | Description | Defaultable |
|---|---|---|---|
| closest_target | string | The station closest to the robot within a certain linear distance (this distance is a parameter within rbk). It may be an empty string, indicating that there are no stations around the robot | Yes |
| source_name | string | The "source_id" in the navigation task currently being executed by the robot | Yes |
| target_name | string | The "id" of the navigation task currently being executed by the robot | Yes |
| percentage | number | In the navigation task currently being executed by the robot, for the corresponding path, the proportion of the part that the robot has completed to the entire path | Yes |
| distance | number | Projection distance of the robot to the "path corresponding to the currently executing navigation task" | Yes |
| task_status_list | array[object] | Task Status List (Field descriptions are detailed in the table below) | Yes |
| info | string | During the navigation process, some prompts from the robot to the user can be output to the front end. This field does not participate in actual logical judgment | Yes |
| ret_code | number | API Error Code | Yes |
| create_on | string | API Upload Timestamp | Yes |
| err_msg | string | Error Message | Yes |

Among them, the description of relevant parameters in task_status_list

| Field Name | Type | Description | Defaultable |
|---|---|---|---|
| task_id | string | Task ID | Yes |
| status | number | Task status<br>StatusNone = 0<br>Waiting = 1<br>Running = 2<br>Suspended = 3<br>Completed = 4<br>Failed = 5<br>Canceled = 6<br>OverTime = 7<br>NotFound = 404 | Yes |

### Response Example

The following data indicates that the robot is navigating using the specified path to go to AP62 -> AP5 -> AP67 in sequence, returning the last completed task and a list of all incomplete tasks

```json
{
  "ret_code": 0,
  "task_status_package": {
    "closest_target": "AP67",
    "distance": 0.00287,
    "info": "",
    "percentage": 0.93491,
    "source_name": "AP5",
    "target_name": "AP67",
    "task_status_list": [
      {
        "status": 4,
        "task_id": "SEER78914",
        "type": 3
      },
      {
        "status": 2,
        "task_id": "SEER78915",
        "type": 3
      }
    ]
  }
}
```

Only return the task status of task_id "SEER78914"

```json
{
  "ret_code": 0,
  "task_status_package": {
    "closest_target": "AP67",
    "distance": -1,
    "info": "",
    "percentage": 0,
    "source_name": "",
    "target_name": "",
    "task_status_list": [
      {
        "status": 4,
        "task_id": "SEER78914",
        "type": 3
      }
    ]
  }
}
```
