# Unbind the specified goods

> Source: https://seer-group.feishu.cn/wiki/QdNgwMBukiXzdQkov5ocClVFnrc (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

> Note: This API is only valid for container vehicles. PS: Container vehicles refer to those configured with container in the robot model file.

> Note: For detailed information query about the bin vehicle container, please refer to robot navigation status or batch data 1

## Request

- **Number**: 6801 (0x1A91)
- **Name**: robot_other_clear_goods_req
- **Description**: Unbind the specified goods
- **JSON Data Area**: See the table below

| Field Name | Type | Description | Can be defaulted |
|---|---|---|---|
| goods_id | string | Goods ID | No |

### Request Example

```
5A 01 00 00 00 00 00 11 1A 91 1A 91 00 00 00 00
```

```json
// Unbind goods zc
{"goods_id":"zc"}
```

```
// Serialized hexadecimal is:
7B 22 67 6F 6F 64 73 5F 69 64 22 3A 22 7A 63 22
7D
```

## Response

- **Number**: 16801 (0x41A1)
- **Name**: robot_other_clear_goods_res
- **Description**: Response for unbinding the specified goods
- **JSON Data Area**: See the table below

| Field Name | Type | Description | Can be defaulted |
|---|---|---|---|
| ret_code | number | API Error Code | Yes |
| create_on | string | API Upload Timestamp | Yes |
| err_msg | string | Error Message | Yes |

### Response Example

```json
{
  "create_on": "2018-01-29T04:09:34.009Z",
  "ret_code": 0
}
```

```
5A 01 00 00 00 00 00 35 41 A4 1A 94 00 00 00 00
7B 22 63 72 65 61 74 65 5F 6F 6E 22 3A 22 32 30
31 38 2D 30 31 2D 32 39 54 30 34 3A 30 39 3A 33
34 2E 30 30 39 5A 22 2C 22 72 65 74 5F 63 6F 64
65 22 3A 30 7D
```
