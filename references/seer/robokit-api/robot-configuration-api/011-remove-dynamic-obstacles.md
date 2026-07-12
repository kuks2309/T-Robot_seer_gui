# Remove Dynamic Obstacles

> Source: https://seer-group.feishu.cn/wiki/JfnpwOxFJiUAmXkEwGscayupn5c (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

## Request

- **API number**: 4352 (0x1100)
- **Name**: robot_config_removeobstacle_req
- **Description**: Remove dynamic obstacles.
- **JSON data area**: See table below.

| Field name | Type | Description | Whether Default |
|---|---|---|---|
| name | string | The name of the inserted obstacle, if default, remove all the inserted dynamic obstacles. | YES |

### Request Example

Example 1: Delete a single

```json
{"name":"1"}
// Remove the dynamic obstacle named "1".
```

```
5A 01 00 01 00 00 00 0C 11 00 00 00 00 00 00 00
7B 22 6E 61 6D 65 22 3A 22 31 22 7D
```

Example 2: Delete multiple

```json
[{"name":"1"},{"name":"2"}]
```

## Response

- **API number**: 14352 (0x3810)
- **Name**: robot_config_removeobstacle_res
- **Description**: Response of removing dynamic obstacles.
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

```
5A 01 00 01 00 00 00 0E 38 10 11 00 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
