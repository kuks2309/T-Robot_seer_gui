# Query the storage bin information seen by the robot

> Source: https://seer-group.feishu.cn/wiki/D76MwXnZKivKAQkI8lZclQfLnZe (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

Version: 3.4.6.2+

## Request

- **Number**: 1803 (0x070B)
- **Name**: robot_status_bins_req
- **Description**: Query the status information of storage bins visible to the robot
- **JSON Data Area**: None

## Response

- **Number**: 11803 (0x71683)
- **Name**: robot_status_bins_res
- **Description**: Response for querying the storage bin status information seen by the robot
- **JSON Data Area**: See the example below:

```json
{
    "header": {
        "pub_nsec":1234,
        "data_nsec":1234,
        "seq":1234,
        "frame_id":"XXX"
    },
    "bins":[{
        "binId": "BIN-1",
        "filled": false,
        "status": 1  // 1 indicates disconnection, 0 indicates connection
    }]
}
```
