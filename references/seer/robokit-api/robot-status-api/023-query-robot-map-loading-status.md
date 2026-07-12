# Query Robot Map Loading Status

> Source: https://seer-group.feishu.cn/wiki/F9kKwAhAuiQyAnkwBkdcyMubnhg (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **API number**: 1022 (0x03FE)
- **Name**: robot_status_loadmap_req
- **Description**: Robot map loading status inquiry
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 03 FE 00 00 00 00 00 00
```

## Response

- **API number**: 11022 (0x2B0E)
- **Name**: robot_status_loadmap_res
- **Description**: Response of robot map loading status inquiry
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| loadmap_status | number | 0 = FAILED(Failed to load map), 1 = SUCCESS(Map loading succeeded), 2 = LOADING(Loading map) | YES |
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

Note:
The map loading status (1022) is used to indicate whether the current map is loaded successfully. When the robot has just booted or the map switching operation occurs, the map loading status will be indicated as LOADING, and the relocation operation cannot be performed at this time. You must wait for the map loading status to change to SUCCESS before relocating.

### Response Example

```json
{
  "loadmap_status": 1
}
```
