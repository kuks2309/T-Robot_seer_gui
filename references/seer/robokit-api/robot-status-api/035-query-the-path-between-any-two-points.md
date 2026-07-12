# Query the Path between Any Two Points

> Source: https://seer-group.feishu.cn/wiki/UUGNwOgnWilq9Yk9GKJcwgpSnxh (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Code**: 1303 (0x0517)
- **Name**: robot_status_get_path_req
- **Description**: Query the path between any two points.
- **JSON data area**: See table below.
- **RBK Version**: 3.4.5.26 +

| Field name | Type | Description | Can default |
|---|---|---|---|
| target_id | string | End of the route | No |
| source_id | string | Starting point of route | No |

### Request Example

```
//{"source_id": "LM1", "target_id":  "LM10"}
5A 01 00 01 00 00 00 00 05 17 00 00 00 00 00 00 
7B 22 73 6F 75 72 63 65 5F 69 64 22 3A 20 22 4C 
4D 31 22 2C 20 22 74 61 72 67 65 74 5F 69 64 22 
3A 20 20 22 4C 4D 31 30 22 7D
```

## Response

- **Code**: 11303 (2c27)
- **Name**: robot_status_info_res
- **Description**: Response to query the path between any two points
- **JSON data area**: see table below

> If there is a key-value Attribute - Value Pair in the JSON Object of the response data area that is not mentioned in the API, it can be ignored directly without paying attention to its meaning. It will not be repeated in the following text.

| Field name | Type | Description | Can default |
|---|---|---|---|
| list | array[string] | Site array | Yes |
| ret_code | number | API error code | Yes |
| create_on | string | API upload timestamp | Yes |
| err_msg | string | Error message | Yes |

### Response Example

```json
{
  "create_on":"2023-08-17T03:36:40.770-0700",
  "err_msg":"param: target_id or source_id is null",
  "ret_code":40002
}
```

```json
// {"source_id": "LM1", "target_id":  3}
{
  "create_on":"2023-08-17T03:49:24.410-0700",
  "err_msg":"param: target_id or source_id is not string",
  "ret_code":40002
}
```

Assuming the response content is:

```json
{
  "create_on":"2023-08-21T18:12:05.305-0700",
  "list":["LM954","LM953","LM952","LM951"],
  "ret_code":0
}
```
