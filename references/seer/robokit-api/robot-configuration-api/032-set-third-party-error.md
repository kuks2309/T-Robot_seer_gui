# Set Third-Party Error

> Source: https://seer-group.feishu.cn/wiki/XcDRwtnkui75yzkCSXFcfFThnid (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

After setting, an error code of 52900 will be generated, the robot stops moving, and Roboshop can see the following alarm: "an error" refers to the content passed in msg.

> Note: An image on the original page could not be exported.

## Request

- **API number**: 4800 (0x12C0)
- **Name**: robot_config_seterror_req
- **Description**: Set third-party error.
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| msg | string | Description of Error, English only | NO |

### Request Example

```
5A 01 00 01 00 00 00 2E 12 C0 00 00 00 00 00 00
```

```json
{"msg":"an error from netprotocol tcp/ip api"}
```

```
// The hexadecimal after serialization is:
7B 22 6D 73 67 22 3A 22 61 6E 20 65 72 72 6F 72 
20 66 72 6F 6D 20 6E 65 74 70 72 6F 74 6F 63 6F 
6C 20 74 63 70 2F 69 70 20 61 70 69 22 7D
```

## Response

- **API number**: 14800 (0x39D0)
- **Name**: robot_config_seterror_res
- **Description**: Response of setting third-party error.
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
5A 01 00 01 00 00 00 0E 39 D0 12 C0 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
