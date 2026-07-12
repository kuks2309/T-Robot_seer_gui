# Notification System File Modification (3.5)

> Source: https://seer-group.feishu.cn/wiki/X9Azws55UiY3FUkt9WRcbMl5nHb (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Code**: 1920 (0x0780)
- **Name**: robot_status_sys_param_change_notice_req
- **Description**: Notify system file modification
- **JSON area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| type | string | System file type<br>Default.ssys: System communication parameters<br>Info.json: robot information<br>Connection.json: connection code | No |

- **Data area**: File content

### Request Example

```json
{
    "type": "default.ssys"
}
```

## Response

- **Code**: 11920 (0x2E90)
- **Name**: robot_status_sys_param_change_notice_res
- **Description**: Response to notify system file modifications
- **JSON data area**: see below

### Response Example

```json
{
    "create_on": "2021-11-10T15:45:30.077Z",
    "ret_code": 0
}
```
