# Set Shelf Description File

> Source: https://seer-group.feishu.cn/wiki/NdafwJblbi47oik83xIc6hOKnfe (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

## Request

- **API number**: 4357 (0x1105)
- **Name**: robot_config_set_shelfshape_req
- **Description**: Set shelf description file
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| object_path | string | Relative path of shelf description file<br>(Contains only 0-9, a-z, A-Z, -, _ instead of illegal characters such as Chinese characters.) | NO |

### Request Example

```
5A 01 00 00 00 00 00 23 11 05 00 00 00 00 00 00
```

```json
{"object_path":"shelf/s0002.shelf"}
```

```
// The hexadecimal after serialization is:
7B 22 6F 62 6A 65 63 74 5F 70 61 74 68 22 3A 22
73 68 65 6C 66 2F 73 30 30 30 32 2E 73 68 65 6C
66 22 7D
```

## Response

- **API number**: 14357 (0x3815)
- **Name**: robot_config_set_shelfshape_res
- **Description**: Response of setting shelf description file.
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
5A 01 00 01 00 00 00 0E 38 15 11 05 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
