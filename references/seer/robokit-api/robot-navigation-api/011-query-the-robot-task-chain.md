# Query the Robot Task Chain

> Source: https://seer-group.feishu.cn/wiki/T0dqwODv2itr0xkcFw1cvPYenog (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Navigation API

## Request

- **API number**: 3101 (0x0C1D)
- **Name**: robot_tasklist_status_req
- **Description**: Query the task chain.
- **JSON data area**: See table below

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| with_robot_status | boolean | If it is true, the status data of the robot is returned. In the current status data, only the electric quantity information is available. | YES |
| task_list_name | string | Name of the task chain to be queried; This task chain is the last executed one (in the executing state). If the task chain can be queried, the details are returned; if not, the taskListStatus returns 404. | YES |

### Request Example

```json
{"task_list_name":"task_20210428203859635","with_robot_status":False}
```

```
// Query the information of task chain task_20210428203859635,
// task_20210428203859635 may the last task chain executed before shutdown,
// or the task chain being executing.
5A 01 00 01 00 00 00 48 0C 1D 00 00 00 00 00 00
7B 22 74 61 73 6B 5F 6C 69 73 74 5F 6E 61 6D 65
22 3A 20 22 74 61 73 6B 5F 32 30 32 31 30 34 32
38 32 30 33 38 35 39 36 33 35 22 2C 20 22 77 69
74 68 5F 72 6F 62 6F 74 5F 73 74 61 74 75 73 22
3A 20 66 61 6C 73 65 7D
```

## Response

- **Number**: 13101 (0x332D)
- **Name**: robot_tasklist_status_res
- **Description**: Query the response of task chain.
- **JSON data area**: See the table below.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| tasklist_status | object | State of task chain (json object); For details, see table below. | YES |
| robot_status | object | State of robot (json object); Currently, only battery information is included. | NO |
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | error message | YES |

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| taskListName | string | Name of task chain | YES |
| taskListStatus | number | State of task chain<br>0 = StatusNone<br>1 = Waiting<br>2 = Running<br>3 = Suspended<br>4 = Completed<br>5 = Failed<br>6 = Canceled<br>7 = OverTime | YES |
| loop | bool | Loop | NO |
| actionGroupId | number | Parallel work group action subscript | YES |
| actionIds | array[number] | action id list | NO |

### Response Example

```json
{
  "create_on": "2021-04-29T17:02:10.561Z",
  "ret_code": 0,
  "tasklist_status": {
    "actionGroupId": 0,
    "actionIds": [
      0
    ],
    "loop": true,
    "taskId": 0,
    "taskListName": "task_20210428203859635",
    "taskListStatus": 2
  }
}
```

```
5A 01 00 01 00 00 00 BD 33 2D 0C 1D 00 00 00 00
7B 22 63 72 65 61 74 65 5F 6F 6E 22 3A 22 32 30
32 31 2D 30 34 2D 32 39 54 31 37 3A 30 33 3A 31
30 2E 31 35 33 5A 22 2C 22 72 65 74 5F 63 6F 64
65 22 3A 30 2C 22 74 61 73 6B 6C 69 73 74 5F 73
74 61 74 75 73 22 3A 7B 22 61 63 74 69 6F 6E 47
72 6F 75 70 49 64 22 3A 30 2C 22 61 63 74 69 6F
6E 49 64 73 22 3A 5B 30 5D 2C 22 6C 6F 6F 70 22
3A 74 72 75 65 2C 22 74 61 73 6B 49 64 22 3A 30
2C 22 74 61 73 6B 4C 69 73 74 4E 61 6D 65 22 3A
22 74 61 73 6B 5F 32 30 32 31 30 34 32 38 32 30
33 38 35 39 36 33 35 22 2C 22 74 61 73 6B 4C 69
73 74 53 74 61 74 75 73 22 3A 32 7D 7D
```
