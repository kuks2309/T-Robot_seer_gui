# API Introduction

> Source: https://seer-group.feishu.cn/wiki/EJ9QwJUIfiIDMQk3OKfcNbHlnZf (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Overview

Robokit opens relevant APIs for robot operations to users. The entire set of APIs uses the TCP request/response Q&A approach, where the robot acts as a server to accept requests from the Client and respond to the Client. API requests consist of a header and a data area. The header is of fixed length and is used to identify basic information about the data packet, as well as the length and type of the data area. The data area is serialized JSON data, and deserialization based on the type information in the header can yield the corresponding JSON object. API responses also consist of a header and a data area. The header is a fixed-length byte obtained based on the request (the relationship between the response header and the corresponding request header is described below), and the data area is also serialized JSON data.

*(image)*

## API Testing and Routines

We have open-sourced the API testing tool on Github, Source , which is written in Qt, and its source code can be used as a reference example. The compiled single Windows executable file can also be downloaded from Release.

If you need a C# routine, please click this link.

## API Category

APIs are divided into six categories, namely Robot Status API, Robot Control API, Robot Navigation API, Robot Configuration API, Other API, and Robot Push API.

1. Robot Status API: Used to query various status variables of the robot, such as position, velocity, alarm information, etc.
2. Robot Control API: Used to send open-loop control commands to the robot, such as forward speed, steering speed, repositioning, etc.
3. Robot Navigation API: Used to send navigation commands to the robot, such as path navigation, translation, rotation, etc.
4. Robot Configuration API: Used to set robot parameters, as well as download and upload maps, etc.
5. Other APIs: Miscellaneous, such as audio control, etc.
6. Robot Push API: Used for the robot to actively push data to the currently connected client.

Each category uses a different port and is independent of each other

## Port

| Category | Port | Allowed number of connections |
|---|---|---|
| Robot Status API | 19204 | 10 |
| Robot Control API | 19205 | 5 |
| Robot Navigation API | 19206 | 5 |
| Robot Configuration API | 19207 | 5 |
| Other APIs | 19210 | 5 |
| Robot Push API | 19301 | 10 |

> Note:
> - The recommended minimum time interval for each port API request is 100 - 200ms; please do not make requests too quickly.
> - The robot will use the TCP KeepAlive mechanism to maintain the liveness of each established TCP connection, and will promptly clear dead connections.
> - If the robot receives any error data packet that does not conform to the message header of this protocol, it will actively close the TCP connection (without replying any information).
> - In other cases, the robot will not actively disconnect, and API users should control when the connection is interrupted themselves.
> - For each connection, the robot processes requests in a question-and-answer format, meaning it will not process the next request until it has responded to the previous one. Therefore, it is recommended that when using it, you first wait to receive the response to the previous request before sending the next one.
