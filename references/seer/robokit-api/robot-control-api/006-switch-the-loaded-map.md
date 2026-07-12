# Switch the loaded map

> Source: https://seer-group.feishu.cn/wiki/TfERw6nmiipPlFkFxCpccedznIb (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Control API

## Request

- **Number**: 2022 (0x07E6)
- **Name**: robot_control_loadmap_req
- **Description**: Switch the loaded map
- **JSON Data Area**: See the table below

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| map_name | string | Name of the map to switch to (cannot contain illegal characters such as Chinese characters, can only use 0-9, a-z, A-Z, -, _) | No |

After parsing the map and ensuring its legality, the current_map in the status query will be updated to the new map. After the response is completed, the map loading status will be switched to "Map Loaded Successfully".

### Request Example

```
5A 01 00 01 00 00 00 15 07 E6 00 00 00 00 00 00
```

```json
{"map_name":"middle"}
```

```
// Serialized hexadecimal is:
7B 22 6D 61 70 5F 6E 61 6D 65 22 3A 22 6D 69 64 64 6C 65 22 7D
```

## Response

- **Number**: 12022 (0x2EF6)
- **Name**: robot_control_loadmap_res
- **Description**: Response to switching the loaded map
- **JSON Data Area**: See the table below

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| ret_code | number | API Error Code | Yes |
| create_on | string | API Upload Timestamp | Yes |
| err_msg | string | Error message | Yes |

### Response Example

```json
{
  "ret_code": 0
}
```
