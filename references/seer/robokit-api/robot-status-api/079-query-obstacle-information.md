# Query obstacle information

> Source: https://seer-group.feishu.cn/wiki/AyEJwSn7Mi5PeUkBodacnTpEnGf (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Number**: 1019 (0x03FB)
- **Name**: robot_status_obstacle_req
- **Description**: Query obstacle information
- **JSON Data Area**: None

### Request Example

```
5A 01 00 00 00 00 00 00 03 FB 03 FB 00 00 00 00
```

## Response

- **Number**: 11019 (2B0B)
- **Name**: robot_status_obstacle_res
- **Description**: Response for querying obstacle information
- **JSON Data Area**: See the table below

| Field Name | Type | Description | Defaultable |
|---|---|---|---|
| user_objects | Json array | Obstacle Information | No |

### Response Example

```json
{
    "create_on": "2025-09-26T14:07:06.924+0800",
    "ret_code": 0,
    "user_objects": [
        {
            "name": "ob1",
            "objects": [
                {
                    "end_x": -4.6594,
                    "end_y": 3.0266,
                    "start_x": -4.6594,
                    "start_y": 3.0266
                },
                {
                    "end_x": -4.6594,
                    "end_y": 3.0266,
                    "start_x": -4.6594,
                    "start_y": 3.0266
                },
                {
                    "end_x": -4.6594,
                    "end_y": 3.0266,
                    "start_x": -4.6594,
                    "start_y": 3.0266
                },
                {
                    "end_x": -4.6594,
                    "end_y": 3.0266,
                    "start_x": -4.6594,
                    "start_y": 3.0266
                }
            ]
        }
    ]
}
```
