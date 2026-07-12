# Set Virtual DI

> Source: https://seer-group.feishu.cn/wiki/KTjHwbdmqiCLPSkqP6Gc0LQPnrc (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

> Note: This API is used to set the state of the virtual DI (Virtual Digital Input) on the robot controller.

## Request

- **Number**: 6020 (0x1784)
- **Name**: robot_other_setvdi_req
- **Description**: Set virtual DI
- **JSON Data Area**: See the table below

| Field Name | Type | Description | Can be defaulted |
|---|---|---|---|
| id | number | ID of virtual DI (the index of the first virtual DI in the DI list is 0, and the ID range is [0, 7]) | No |
| status | boolean | true represents high level, false represents low level | No |

### Request Example

```
5A 01 00 01 00 00 00 17 17 84 00 00 00 00 00 00
```

```json
{"id":1,"status":false}
```

```
// After serialization, the hex is:
7B 22 69 64 22 3A 31 2C 22 73 74 61 74 75 73 22 
3A 66 61 6C 73 65 7D
```

## Response

- **Number**: 16020 (0x3E94)
- **Name**: robot_other_setvdi_res
- **Description**: Set the response of the virtual DI
- **JSON Data Area**: See the table below

| Field Name | Type | Description | Can be defaulted |
|---|---|---|---|
| ret_code | number | API Error Code | Yes |
| create_on | string | API Upload Timestamp | Yes |
| err_msg | string | Error Message | Yes |

### Response Example

```json
{
  "ret_code": 0
}
```

```
5A 01 00 01 00 00 00 0E 3E 94 17 84 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
