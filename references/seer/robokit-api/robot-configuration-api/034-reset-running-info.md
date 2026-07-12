# Reset Running Info

> Source: https://seer-group.feishu.cn/wiki/EVomwjoSmipliCk271WcNv6Cnwf (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

## Request

- **API number**: 4450 (0x1162)
- **Name**: robot_config_clear_odo_req
- **Description**: reset running info
- **JSON data area**: None

### Request Example

```
// The accumulated mileage, today's accumulated mileage, accumulated running time, running time clear zero
5A 01 00 00 00 00 00 00 11 62 00 00 00 00 00 00
```

## Response

- **API number**: 14450 (0x3872)
- **Name**: robot_config_clear_odo_res
- **Description**: response of resetting running info
- **JSON data area**: See table below

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

### Response Example

```json
{
        "create_on": "2021-12-09T11:53:51.822Z",
        "ret_code": 0
}
```

```
5A 01 00 00 00 00 00 35 38 72 11 62 00 00 00 00
7B 22 63 72 65 61 74 65 5F 6F 6E 22 3A 22 32 30
32 31 2D 31 32 2D 30 39 54 31 31 3A 35 33 3A 35
31 2E 38 32 32 5A 22 2C 22 72 65 74 5F 63 6F 64
65 22 3A 30 7D
```
