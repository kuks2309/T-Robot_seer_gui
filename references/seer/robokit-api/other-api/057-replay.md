# Replay

> Source: https://seer-group.feishu.cn/wiki/RxfBwajKfi4t5Gk3WkQcJ5H2nRf (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

## Request

- **Code**: 6910 (0x1AFE)
- **Name**: robot_other_replay_req
- **Description**: Replay Plugin API
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| api_type | string | API type, "record_start" means start collection, "record_end" means stop collection, "replay" means start replay, "replay_end" means stop replay | No |
| filename | string | When "api_type" is "replay", it indicates the file name to be parsed | Yes |
| timestamp | string | When "api_type" is "replay", it means to replay from the timestamp, and pass null value in other cases | Yes |

### Request Example

```json
{
  "api_type": "replay", 
  "timestamp": 1678790955854
}
```

## Response

- **Code**: 16910 (0x420E)
- **Name**: robot_other_replay_res
- **Description**: Replay plugin API response
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| api_type | string | Indicates the requested api_type | No |
| start | string | When the requested "api_type" is "replay", return the timestamp at the beginning of the file | Yes |
| end | string | When the requested "api_type" is "replay", return the end of the file timestamp | Yes |
| ret_code | number | API error code | Yes |
| create_on | string | API upload timestamp | Yes |
| err_msg | string | Error message | Yes |

### Response Example

```json
{
  "api_type": "record_start",
  "create_on": "2022-06-10T14:45:41.849Z",
  "ret_code": 0,
}
```
