# Start map scanning

> Source: https://seer-group.feishu.cn/wiki/WRr0w7zPWiXxA7kQOlscsNrcnBe (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

> Note: If you want to receive real-time map scanning data, please listen on UDP port 19301, and the data format is binary rbk.protocol.Message_MapLog. (After 3.4.6.17, port 19210 is used for active upload)

> Note: To receive real-time map scanning image frames, request HTTP port 9301, url: http://ip:9301/slam, method: Get, content-type: image/png.

## Request

- **Number**: 6100 (0x17D4)
- **Name**: robot_other_slam_req
- **Description**: Start map scanning
- **JSON Data Area**: See the table below

| Field Name | Type | Description | Can be defaulted |
|---|---|---|---|
| slam_type | int | Map Scanning Type:<br>1 = 2D map scanning<br>2 = 2D real-time map scanning (real_time must be true)<br>3 = 3D map scanning<br>4 = 3D real-time map scanning (real_time needs to be true) | Yes |
| real_time | bool | Whether to enable real-time map scanning data transmission, default is false | Yes |
| screen_width | number | Screen Width (Pixels) | Yes |
| screen_height | number | Screen height (pixels) | Yes |

### Request Example

```
5A 01 00 01 00 00 00 12 17 D4 00 00 00 00 00 00
```

```json
{"real_time":true}
```

```
// After serialization, the hex is:
7B 22 72 65 61 6C 5F 74 69 6D 65 22 3A 74 72 75 
65 7D
```

## Response

- **Number**: 16100 (0x3EE4)
- **Name**: robot_other_slam_res
- **Description**: Response to starting map scanning
- **JSON Data Area**: See the table below

| Field Name | Type | Description | Can be defaulted |
|---|---|---|---|
| ret_code | number | API Error Code | Yes |
| create_on | string | API Upload Timestamp | Yes |
| err_msg | string | Error Message | Yes |

### Response Example

```json
{
  "ret_code": 0
}
```

```
5A 01 00 01 00 00 00 0E 3E E4 17 D4 00 00 00 00
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```

## New Mechanism

When receiving the API to start map scanning and real_time is true or slam_type = 4, start subscribing. When the network plugin subscribes to the Message_MapLogData message, the requester will continuously receive responses until receiving the instruction to stop map scanning. The message number is 17002, the json area is empty, and the data area is the serialized Message_MapLogData message.
