# TCP Client Mode

> Source: https://seer-group.feishu.cn/wiki/T6izwx7XlirOv0kjBdIcaLFNnth (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Overview

(3.4.6.13 + available)

The TCPClient in the model file contains five settings: ip, port, timeout time, whether to reconnect, and the number of reconnections. When the timeout time is 0, the timeout time is not set.

After setting and saving the upload in the model file, Robokit will attempt to connect to the IP and port in the settings. After the connection is successful, it will actively send a message in JSON format with the following fields. The server level needs to respond to a message that conforms to the RBK message format. The response message is not processed and only represents receipt. After the connection is successful, the server level can actively send a request API.

| Field name | Type | Description |
|---|---|---|
| name | string | Robot name |
| ip | string | Client ip |
| port | number | Client port |

## Request

Same server mode

## Response

Same server mode
