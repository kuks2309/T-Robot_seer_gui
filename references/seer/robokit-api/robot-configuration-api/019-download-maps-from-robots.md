# Download Maps from Robots

> Source: https://seer-group.feishu.cn/wiki/KSjtw2ZbYibIQkkw8W9cbyrYnvb (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

## Request

- **Code**: 4011 (0x0FAB)
- **Name**: robot_config_downloadmap_req
- **Description**: Download maps from robots
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| map_name | string | Map name (cannot contain illegal characters such as Chinese, can only use 0-9, a-z, A-Z, -, _) | No |

### Request Example

```json
{"map_name":"default"}
```

```
// Request a map named default in the robot
5A 01 00 00 00 00 00 16 0F AB 00 00 00 00 00 00
7B 22 6D 61 70 5F 6E 61 6D 65 22 3A 22 64 65 66 
61 75 6C 74 22 7D
```

## Response

- **Code**: 14011 (0x36BB)
- **Name**: robot_config_downloadmap_res
- **Description**: Response to downloading maps from robots
- **JSON data area**: see below

> Note:
> If no error occurs, the contents of the data area are the entire json format map. For map details, please refer to Appendix C: Map Format.

> Note:
> If an error occurs, the data area is the following table:

| Field name | Type | Description | Can default |
|---|---|---|---|
| ret_code | number | API error code | Yes |
| create_on | string | API upload timestamp | Yes |
| err_msg | string | Error message | Yes |

### Response Example

```json
{
  "err_msg": "no this map file",
  "ret_code": 40051
}
```

```
5A 01 00 01 00 00 00 2F 36 BB 0F AB 00 00 00 00
7B 22 65 72 72 5F 6D 73 67 22 3A 22 6E 6F 20 74 
68 69 73 20 6D 61 70 20 66 69 6C 65 22 2C 22 72 
65 74 5F 63 6F 64 65 22 3A 34 30 30 35 31 7D
```
