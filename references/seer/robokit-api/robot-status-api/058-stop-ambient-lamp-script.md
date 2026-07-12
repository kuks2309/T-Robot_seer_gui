# Stop Ambient Lamp Script

> Source: https://seer-group.feishu.cn/wiki/IDjUwUpwYiq0aykqfRQclBF1nfF (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Code**: 1904 (0x0770)
- **Name**: robot_status_stopdmxscript_req
- **Description**: Stop ambient lamp script
- **JSON data area**: None

### Request Example

```
5A 01 00 00 00 00 00 00 07 70 07 70 00 00 00 00
```

## Response

- **Code**: 11904 (0x2E80)
- **Name**: robot_status_stopdmxscript_res
- **Description**: Stop the ambient lamp script response
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| ret_code | number | API error code | Yes |
| create_on | string | API upload timestamp | Yes |
| err_msg | string | Error message | Yes |

### Response Example

```json
{
  "create_on": "2022-05-16T16:59:07.224Z",
  "ret_code": 0
}
```
