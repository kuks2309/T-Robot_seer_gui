# Query the Cost Map

> Source: https://seer-group.feishu.cn/wiki/PbYNwzJqmiYC6DkppvscUB80nAe (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Code**: 1513 (0x05E9)
- **Name**: robot_status_costmap_req
- **Description**: Query robot cost map
- **JSON data area**: None

### Request Example

```
5A 01 00 00 00 00 00 00 05 E9 06 E1 00 00 00 00
```

## Response

- **Code**: 11513 (0x2CF9)
- **Name**: robot_status_costmap_res
- **Description**: Response to query robot cost map
- **Data Area**: Serialized Message_Grid
