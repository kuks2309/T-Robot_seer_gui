# Clear the specified navigation path

> Source: https://seer-group.feishu.cn/wiki/BwOwwsGVwioRvxkkUFUcj0HinIg (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Navigation API

Clear the site sequence issued by the specified path navigation [3066], and the robot will stop moving

## Request

- **Number**: 3067 (0x0BFB)
- **Name**: robot_task_cleartargetlist_req
- **Description**: Clear the specified navigation path
- **JSON Data Area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 0B FB 00 00 00 00 00 00
```

## Response

- **Number**: 13067 (0x330B)
- **Name**: robot_task_cleartargetlist_res
- **Description**: Clear the response of the specified navigation path
- **JSON Data Area**: See the table below

| Field Name | Type | Description | can be defaulted |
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
5A 01 00 01 00 00 00 0E 33 0B 0B FB 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
