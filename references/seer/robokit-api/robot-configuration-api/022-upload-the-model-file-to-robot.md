# Upload the Model File to Robot

> Source: https://seer-group.feishu.cn/wiki/Oy4QwcFkLiK4rCk55EkcYu4snVg (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

## Request

- **API number**: 4200 (0x1068)
- **Name**: robot_config_model_req
- **Description**: upload the model file to robot
- **JSON data area**: See below

> Note:
> The content in the data area is a MODEL file in JSON format. For details about the model file format, see Model File Format.

### Request Example

> Note:
> The contents of the data area are model files in json format. Please refer to the model file format for details of the model file format.

## Response

- **API number**: 14200 (0x3778)
- **Name**: robot_config_model_res
- **Description**: response of uploading the model file to robot
- **JSON data area**: See table below

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

### Response Example

```json
{
  "create_on":"2024-05-07T13:38:57.881+0800",
  "ret_code":0
}
```
