# Configure DI

> Source: https://seer-group.feishu.cn/wiki/ShSKwldHBiUHwMkl4dQczzt5ntg (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

## Request

- **Code**: 4140 (0x102C)
- **Name**: robot_config_DI_req
- **Description**: Configuring DI
- **JSON data area**: see table below

> Note:
> Is DI enabled for configuring a certain ID?

| Field name | Type | Description | Can default |
|---|---|---|---|
| id | number | DI's id | No |
| valid | boolean | Enable or not, false = disabled, true = enabled | No |

### Request Example

```json
{
  "id":1,
  "valid":true 
}
```

## Response

- **Code**: 14140 (0x373C)
- **Name**: robot_config_DI_res
- **Description**: Configure the response of DI
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| ret_code | number | API error code | Yes |
| create_on | string | API upload timestamp | Yes |
| err_msg | string | Error message | Yes |

### Response Example

```json
{
  "create_on":"2024-05-07T13:34:59.749+0800",
  "ret_code":0
}
```
