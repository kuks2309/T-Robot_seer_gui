# Bind Goods to Containers

> Source: https://seer-group.feishu.cn/wiki/R3AFw8lAti5XGmkWdZRcMkIKnUe (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

> Note: This API only applies to carton transfer autonomous robots. PS: Carton transfer autonomous robots refer to vehicles with container configured in the robot model file.

> Note: For more information about container, please refer to Robot Navigation Status Inquiry or Batch Data Inquiry 1.

## Request

- **API number**: 6804 (0x1A94)
- **Name**: robot_other_set_container_goods_req
- **Description**: Bind goods to containers.
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| goods_id | string | ID of goods | NO |
| container_name | string | Name of container(set container in model file) | NO |
| desc | string | Goods description | NO |

### Request Example

```
5A 01 00 00 00 00 00 3D 1A 94 1A 94 00 00 00 00
```

```json
// Bind good1 to the container named 1
{"goods_id":"good1","container_name":"1","desc":"first good"}
```

```
// After serialization, the hex is:
7B 22 67 6F 6F 64 73 5F 69 64 22 3A 22 67 6F 6F
64 31 22 2C 22 63 6F 6E 74 61 69 6E 65 72 5F 6E
61 6D 65 22 3A 22 31 22 2C 22 64 65 73 63 22 3A
22 66 69 72 73 74 20 67 6F 6F 64 22 7D
```

## Response

- **API number**: 16804 (0x41A4)
- **Name**: robot_other_set_container_goods_res
- **Description**: Response of binding goods to containers.
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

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
