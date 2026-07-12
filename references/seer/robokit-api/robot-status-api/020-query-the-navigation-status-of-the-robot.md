# Query the navigation status of the robot

> Source: https://seer-group.feishu.cn/wiki/BnYCw0QYHiku1zkr0RacAJ48nsc (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Number**: 1020 (0x03FC)
- **Name**: robot_status_task_req
- **Description**: Query the robot's current navigation status, navigation stations, navigation-related paths (stations already passed, stations yet to be passed), etc.
- **JSON Data Area**: See the table below

| Field Name | Type | Description | Defaultable |
|---|---|---|---|
| simple | boolean | Whether to return only simple data, true = yes, false = no, default is no | Yes |

### Request Example

```
5A 01 00 01 00 00 00 00 03 FC 00 00 00 00 00 00
```

```
// Only return simple data
// {"simple":true}
5A 01 00 01 00 00 00 0F 03 FC 00 00 00 00 00 00
7B 22 73 69 6D 70 6C 65 22 3A 74 72 75 65 7D
```

## Response

- **Number**: 11020 (0x2B0C)
- **Name**: robot_status_task_req
- **Description**: Response to query the current navigation status of the robot
- **JSON Data Area**: See the table below

If there are Attribute–Value Pairs in the JSON Object of the response data area that are not mentioned in the API, they can be directly ignored without needing to concern about their meanings, and this will not be repeated below.

If only simple data is returned, only task_status will be present in the fields of the following table

| Field Name | Type | Description | Defaultable |
|---|---|---|---|
| task_status | number | 0 = NONE, 1 = WAITING (this state is currently impossible), 2 = RUNNING, 3 = SUSPENDED, 4 = COMPLETED, 5 = FAILED, 6 = CANCELED | Yes |
| task_type | number | Navigation type, 0 = no navigation, 1 = free navigation to any point, 2 = free navigation to a site, 3 = path navigation to a site, 7 = translational rotation, 100 = other | Yes |
| target_id | string | The current navigation destination site. This field is only valid when task_type is 2 or 3. When task_status is RUNNING, it indicates that the navigation to this site is in progress; when task_status is COMPLETED, it indicates that the site has been reached; when task_status is FAILED, it indicates that the navigation to this site has failed; when task_status is SUSPENDED, it indicates that the navigation to this site has been paused. | Yes |
| target_point | array[number] | The coordinate point to which the current navigation is headed is an array containing three elements, representing the x, y, and r coordinates in the world coordinate system respectively. This field is only valid when task_type is 1. When task_status is RUNNING, it indicates that the navigation is in progress towards this coordinate point; when task_status is COMPLETED, it means that the coordinate point has been reached; when task_status is FAILED, it means that the navigation to this coordinate point has failed; when task_status is SUSPENDED, it means that the navigation to this coordinate point has been paused. | Yes |
| finished_path | array[string] | Stations already passed on the current navigation path, an array of stations, this field is only valid when task_type is 3. All intermediate points already passed will be listed here | Yes |
| unfinished_path | array[string] | Stations on the current navigation path that have not yet been passed, represented as an array of stations, are only valid when task_type is 3. All intermediate points that have not yet been passed will be listed here. | Yes |
| move_status_info | string | Navigation Task Additional Information | Yes |
| containers | object array | Bin status (only meaningful for carton transfer autonomous robots) | Yes |
| ret_code | number | API Error Code | Yes |
| create_on | string | API Upload Timestamp | Yes |
| err_msg | string | Error Message | Yes |

### Response Example

The following data indicates that the robot is using path navigation to reach the station with the ID "LM6", the stations it has already passed are LM1, LM2, LM3, and the stations it has not yet passed are LM4, LM5, LM6

```json
{
        "task_status": 2,
        "task_type": 3,
        "target_id": "LM1",
        "finished_path": [
                "LM1",
                "LM2",
                "LM3"
        ],
        "unfinished_path": [
                "LM4",
                "LM5",
                "LM6"
        ],
        "containers": [{
                "container_name": "1",
                "desc": "first good",
                "goods_id": "good1",
                "has_goods": true
        }, {
                "container_name": "2",
                "desc": "",
                "goods_id": "",
                "has_goods": false
        }]
}
```

If only simple data is returned (the data area has only 17 characters):

```json
{"task_status":4}
```
