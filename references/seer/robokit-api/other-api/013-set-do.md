# Set DO

> Source: https://seer-group.feishu.cn/wiki/HSFMwWYXCipTEkk9Is5cTNlFnfd (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

> Note: This API is used to set the DO (Digital Output) status on the robot controller.

## Request

- **Number**: 6001 (0x1771)
- **Name**: robot_other_setdo_req
- **Description**: Set DO
- **JSON Data Area**: See the table below

| Field Name | Type | Description | Can be defaulted |
|---|---|---|---|
| id | number | DO's ID | No |
| status | boolean | true represents high level, false represents low level | No |

### Request Example

```
5A 01 00 01 00 00 00 17 17 71 00 00 00 00 00 00
```

```json
{"id":3,"status":false}
```

```
// After serialization, the hex is:
7B 22 69 64 22 3A 33 2C 22 73 74 61 74 75 73 22 
3A 66 61 6C 73 65 7D
```

## Response

- **Number**: 16001 (0x3E81)
- **Name**: robot_other_setdo_res
- **Description**: Set the response of DO
- **JSON Data Area**: See the table below

| Field Name | Type | Description | Can be defaulted |
|---|---|---|---|
| ret_code | number | API Error Code | Yes |
| create_on | string | API Upload Timestamp | Yes |
| err_msg | string | Error Message | Yes |

### Response Example

```json
{
  "create_on":"2024-05-07T10:40:09.672+0800",
  "ret_code":0
}
```
