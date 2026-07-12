# Unbind Goods from Designated Containers

> Source: https://seer-group.feishu.cn/wiki/LlHAwlrHCi6UXUkufzrc0HFjnrd (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

> Note: This API only applies to container vehicles. PS: Container vehicles refer to vehicles with containers configured in the robot model file.

> Note: For more information about containers, please refer to Query Robot Navigation Status or Query Batch Data 1.

## Request

- **API number**: 6802 (0x1A92)
- **Name**: robot_other_clear_container_req
- **Description**: unbind goods from designated containers
- **JSON data area**: See table below

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| container_name | string | name of container(set container in model file) | NO |

### Request Example

```
5A 01 00 00 00 00 00 16 1A 92 1A 92 00 00 00 00
```

```json
// unbind goods in container 1
{"container_name":"1"}
```

```
// After serialization, the hex is:
7B 22 63 6F 6E 74 61 69 6E 65 72 5F 6E 61 6D 65
22 3A 22 31 22 7D
```

## Response

- **API number**: 6802 (0x1A92)
- **Name**: robot_other_clear_container_res
- **Description**: response of unbinding goods from designated containers
- **JSON data area**: See table below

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
