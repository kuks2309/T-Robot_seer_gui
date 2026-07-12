# Set Third-Party Warning

> Source: https://seer-group.feishu.cn/wiki/Fzf3wyAbyiUGcdkshdOcvCGenvc (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

After setting, warning code of 54900 will be generated, and Roboshop can see the following alarm: "a warning" refers to the content passed in msg.

> Note: An image on the original page could not be exported.

## Request

- **API number**: 4802 (0x12C2)
- **Name**: robot_config_setwarning_req
- **Description**: Set third-party warning.
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| msg | string | Description of Warning, English only | NO |

### Request Example

```
5A 01 00 01 00 00 00 2F 12 C2 00 00 00 00 00 00
```

```json
{"msg":"a warning from netprotocol tcp/ip api"}
```

```
// The hexadecimal after serialization is:
7B 22 6D 73 67 22 3A 22 61 20 77 61 72 6E 69 6E 
67 20 66 72 6F 6D 20 6E 65 74 70 72 6F 74 6F 63 
6F 6C 20 74 63 70 2F 69 70 20 61 70 69 22 7D
```

## Response

- **API number**: 14802 (0x39D2)
- **Name**: robot_config_setwarning_res
- **Description**: Response of setting third-party warning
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
5A 01 00 01 00 00 00 0E 39 D2 12 C2 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
