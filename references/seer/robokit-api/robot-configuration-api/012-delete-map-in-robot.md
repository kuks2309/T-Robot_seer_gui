# Delete Map in Robot

> Source: https://seer-group.feishu.cn/wiki/UeuGwKyY1irgdIkgERKcu7zGnEb (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

## Request

- **API number**: 4012 (0x0FAC)
- **Name**: robot_config_removemap_req
- **Description**: Delete map in robot
- **JSON data area**: See table below.

| Field name | Type | Description | Whether Default |
|---|---|---|---|
| map_name | string | Map name (cannot contain illegal characters such as Chinese, can only use 0-9, a-z, A-Z, -, _) | NO |

### Request Example

```json
{"map_name":"20210126173805395"}
// Remove the map named 20210126173805395 in robot
```

```
5A 01 00 01 00 00 00 20 0F AC 00 00 00 00 00 00
7B 22 6D 61 70 5F 6E 61 6D 65 22 3A 22 32 30 32
31 30 31 32 36 31 37 33 38 30 35 33 39 35 22 7D
```

## Response

- **API number**: 14012 (0x36BC)
- **Name**: robot_config_removemap_res
- **Description**: Response of deleting map in robot
- **JSON data area**: See table below.

| Field name | Type | Description | Whether Default |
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

```
5A 01 00 01 00 00 00 0E 36 BC 0F AC 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
