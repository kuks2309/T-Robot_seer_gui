# Cancel Relocation

> Source: https://seer-group.feishu.cn/wiki/ZMPhwnVQ6iXxbDkxcv1ccYCAnfe (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Control API

It is used to cancel the relocation process. If the relocation is currently being performed (that is, when reloc_status = 2), the relocation will be canceled, the position of the robot will return to the position before the relocation instruction is sent, and the reloc_status will equal to 3 (relocation success). If there is no relocation currently in progress, this command has no effect.

## Request

- **API number**: 2004 (0x07D4)
- **Name**: robot_control_cancelreloc_req
- **Description**: Cancel relocation.
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 07 D4 00 00 00 00 00 00
```

## Response

- **API number**: 12004 (0x2EE4)
- **Name**: robot_control_cancelreloc_res
- **Description**: Response of cancelling relocation
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

### Response Example

```json
{
  "ret_code": 0
}
```
