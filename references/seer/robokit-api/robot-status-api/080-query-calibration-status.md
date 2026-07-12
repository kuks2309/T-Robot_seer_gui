# Query calibration status

> Source: https://seer-group.feishu.cn/wiki/HtrHw0RDTikhRrkFSeNc0Gw1nbe (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Number**: 1023 (0x03FF)
- **Name**: robot_status_calibration_req
- **Description**: Query calibration status
- **JSON Data Area**: None

### Request Example

```
5A 01 00 00 00 00 00 00 03 FF 03 FF 00 00 00 00
```

## Response

- **Number**: 11023 (0x2B0F)
- **Name**: robot_status_calibration_res
- **Description**: Response for querying calibration status
- **JSON Data Area**: See the table below

| Field Name | Type | Description | Defaultable |
|---|---|---|---|
| calib_status | json | Calibration status of the old version | No |
| calib2_status | json | New version calibration status (if this field exists, ignore calib_status) | Yes |

### Response Example

```json
{
    "calib2_status": {
        "desc": "",
        "status": 0
    },
    "calib_status": {
        "desc": "",
        "status": 0
    },
    "create_on": "2025-09-26T14:16:41.837-1100",
    "ret_code": 0
}
```
