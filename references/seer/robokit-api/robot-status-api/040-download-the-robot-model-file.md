# Download the Robot Model File

> Source: https://seer-group.feishu.cn/wiki/BmPnw3gjaiPGHekSJs7cpyN6nhc (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **API number**: 1500 (0x05DC)
- **Name**: robot_status_model_req
- **Description**: download the robot model file
- **JSON data area**: None.

### Request Example

Omitted.

## Response

- **API number**: 11500 (0x2CEC)
- **Name**: robot_status_model_res
- **Description**: response of downloading the robot model file
- **JSON data area**: See below.

If no error occurs, the content in the data area is the robot model file in json format.

### Response Example

> Note: An embedded element on the original page could not be exported (viewable only in Feishu Docs).
