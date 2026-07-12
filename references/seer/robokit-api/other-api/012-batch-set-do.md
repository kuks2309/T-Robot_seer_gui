# Batch set DO

> Source: https://seer-group.feishu.cn/wiki/B9RswwIEnigv5HkyHBVc2YPHnbb (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

> Note: This API is used to batch set the DO (Digital Output) status on the robot controller.

## Request

- **Number**: 6002 (0x1772)
- **Name**: robot_other_setdos_req
- **Description**: Batch set DO
- **JSON Data Area**: See below

```json
//The data area must be a JSON array, and each object in the array must be the same as in the 6001 instruction
//The following are the states for setting DO 0, 1, 2, and 3 simultaneously, set to high, high, low, and low respectively
[
  {"id":0,"status":true},
  {"id":1,"status":true},
  {"id":2,"status":false},
  {"id":3,"status":false}
]
```

### Request Example

```json
[
  {"id":0,"status":true},
  {"id":1,"status":true},
  {"id":2,"status":false},
  {"id":3,"status":false},
  {"id":4,"status":true},
  {"id":5,"status":true},
  {"id":6,"status":false}
]
```

## Response

- **Code**: 16002 (0x3E82)
- **Name**: robot_other_setdos_res
- **Description**: Batch setting of DO responses
- **JSON Data Area**: See the table below

| Field Name | Type | Description | Can be defaulted |
|---|---|---|---|
| ret_code | number | API Error Code | Yes |
| create_on | string | API Upload Timestamp | Yes |
| err_msg | string | Error Message | Yes |

### Response Example

```json
{
  "create_on": "2024-05-07T13:54:38.796+0800",
  "ret_code": 0
}
```
