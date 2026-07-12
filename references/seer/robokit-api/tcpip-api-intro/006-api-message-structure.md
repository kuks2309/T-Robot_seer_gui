# API Message Structure

> Source: https://seer-group.feishu.cn/wiki/P934wlJOSiif4skSklfcLFDfnlM (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Overview

## API Structure

| Name | Content | Length (byte) | Description |
|---|---|---|---|
| Message Synchronization Header | 0x5A | 1 ( uint8 ) | Message synchronization header, used to determine the start of the message header. |
| Protocol Version | 1 | 1 ( uint8 ) | The major version number of the protocol.<br>RBK3.4 fill with 0x01<br>RBK3.5 fill with 0x02 |
| Serial Number |  | 2 ( uint16 ) | The sequence number of the request and response (0 ~ 65535), this field is the same for the request packet and the response packet, and the API user fills in the sequence number themselves. The robot uses this sequence number for the response to each request. |
| DataTotalLength |  | 4 ( uint32 ) | Data total length, that is, the total data length that needs to be processed by Robokit. |
| Message Type (Number) |  | 2 ( uint16 ) | identifies the type of the message, i.e., the API number, details are shown in the following text (chapters of each API) |
| Internal Use Area |  | 6 ( uint8[6] ) | For internal use within the program (no need to pay attention to the content of this area, as its content may not be 0 and may change).<br>The 3rd and 4th positions serve as the routing area length (APIs that include both the routing area and data use this data).<br>The 5th position is used as the compression type, and the meaning of the number is shown in Compression Type (if compression is selected, the length of the json area is the length before compression). |
| Data Area |  | Depends on the length of the data area in the header | JSON serialized data content (if it contains both the routing area and data, it is the concatenated string of the routing area and data). |

```c
#include <stdint.h>
struct ProtocolHeader {
    uint8_t  m_sync;
    uint8_t  m_version;
    uint16_t m_number;
    uint32_t m_length;
    uint16_t m_type;
    uint8_t  m_reserved[6];
};
```

As shown in the table above, the length of the message header is 1 + 1 + 2 + 4 + 2 + 6 = 16 bytes, and the length of the message header for requests and responses is the same.

1. If a message type does not have a data area, then the content of the data area length is 0x00000000.
2. The message type (number) must be one of the following API numbers; if the robot receives an undefined message type, it will respond with an error.
3. If the format of the message header is incorrect and cannot be parsed, the robot will disconnect and not respond at all.
4. If there is an error in parsing the data area, an error will also be responded.
5. The range of message types (numbers) for various APIs is as shown in the following table:

| API Type | Port Number | Message Type Range |
|---|---|---|
| Robot Status API | 19204 | 1000~1999 |
| Robot Control API | 19205 | 2000~2999 |
| Robot Navigation API | 19206 | 3000~3999 |
| Robot Configuration API | 19207 | 4000~4999 |
| Other APIs | 19210 | 6000~6999 |

> Note:
> 1. Every request with a correct message header will have a response. The number is used to match the request with the response. Generally, the number of the response is the request number plus 10000 (0x2710).
> 2. The robot will never actively send data under any circumstances
> 3. If the robot receives a message type that does not belong to a certain port, it will respond with an error.
> 4. The 6 bytes of the reserved area must be filled and cannot be omitted, and can be filled with 0x000000000000.
> 5. When the fifth bit of the reserved area is a supported compression format, the request message will be decompressed, and the response message will be in the corresponding compression format.

## Compression Type (after 3.4.6.1801)

| Number | Request Compression Type | Response Compression Type |
|---|---|---|
| 0 | Do not compress | Do not compress |
| 1 | gzip | gzip |
| 2 | zlib | zlib |
| 3 | brotli | brotli |
| 101 | Do not compress | gzip |
| 102 | Do not compress | zlib |
| 103 | Do not compress | brotli |
| 201 | gzip | Do not compress |
| 202 | zlib | Do not compress |
| 203 | brotli | Do not compress |

### Request Example

Take the Request No. 2002 (0x07D2) in the following text as an example.

The structure of the request data area is as follows:

| Field Name | Type | Description | Can be defaulted |
|---|---|---|---|
| x | number | X coordinate in the world coordinate system, unit: m | Yes |
| y | number | y coordinate in the world coordinate system, unit: m | Yes |
| angle | number | Angle in the world coordinate system, unit: rad | Yes |

2002(0x07D2) is a relocation request, with parameters being x-coordinate, y-coordinate, and the standard JSON object is as follows:

```json
{
  "x": 10.0,
  "y": 3.0,
  "angle": 0
}
```

In the message, the above JSON object needs to be serialized and stuffed into the data area of the message, and the length after serialization should be filled into the data area length in the message header.

The serialized data is `{"x":10.0,"y":3.0,"angle":0}`, converted to hexadecimal is `7B 22 78 22 3A 31 30 2E 30 2C 22 79 22 3A 33 2E 30 2C 22 61 6E 67 6C 65 22 3A 30 7D`, with a length of 28(0x1c) bytes, so the header is `5A 01 00 01 00 00 00 1C 07 D2 00 00 00 00 00 00`, and concatenating the header with the data area results in a request as follows (44 bytes in total):

```
5A 01 00 01 00 00 00 1C 07 D2 00 00 00 00 00 00 
7B 22 78 22 3A 31 30 2E 30 2C 22 79 22 3A 33 2E 30 2C 22 61 6E 67 6C 65 22 3A 30 7D
```

### Response Example

Take the 11004 (0x2AFC) response in the following text as an example.

The structure of the response data area is as follows:

| Field Name | Type | Description | Can be defaulted |
|---|---|---|---|
| x | number | The x-coordinate of the robot, unit: m | Yes |
| y | number | The y-coordinate of the robot, unit: m | Yes |
| angle | number | Angle coordinates of the robot, unit: rad | Yes |
| confidence | number | Robot Positioning Confidence Level, Range [0, 1] | Yes |
| ret_code | number | API Error Code | Yes |

The order of keys in the JSON Object of the data area returned each time is not guaranteed, because JSON does not specify this.

The current position of the robot is x = 6.0, y = 2.0, angle = 1.57, confidence = 0.9, represented as a JSON object as follows:

```json
{
  "ret_code": 0,
  "x": 6.0,
  "y": 2.0,
  "angle": 1.57,
  "confidence": 0.9
}
```

The serialized data is `{"ret_code":0,"x":6.0,"y":2.0,"angle":1.57,"confidence":0.9}`, and its hexadecimal representation is

```
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 2C 22 78 22 3A 36 2E 30 2C 22 79 22 3A 32 2E 30 2C 22 61 6E 67 6C 65 22 3A 31 2E 35 37 2C 22 63 6F 6E 66 69 64 65 6E 63 65 22 3A 30 2E 39 7D
```

Length is 60 (0x3C) bytes, so the header of the response is `5A 01 00 01 00 00 00 3C 2A FC 00 00 00 00 00 00`. After splicing, the data is as follows (76 bytes in total):

```
5A 01 00 01 00 00 00 3C 2A FC 00 00 00 00 00 00 
7B 22 72 65 74 5F 63 6F 64 65 22 3A 30 2C 22 78 22 3A 36 2E 30 2C 22 79 22 3A 32 2E 30 2C 22 61 6E 67 6C 65 22 3A 31 2E 35 37 2C 22 63 6F 6E 66 69 64 65 6E 63 65 22 3A 30 2E 39 7D
```

## Response Structure

The API response data area typically contains the following fields:

| Field Name | Type | Description | Can be defaulted |
|---|---|---|---|
| ret_code | number | API Error Code | Yes |
| create_on | string | API Upload Timestamp (added in version 3.3.3.59 and above) | Yes |
| err_msg | string | Error Message | Yes |

- The API error code is the error code contained in the JSON object of the response data area (ret_code), which is used to indicate errors such as unsuccessful execution of the request or request errors. If ret_code is 0 or missing, it indicates that there is no error; if it is not 0, it indicates that an error has occurred. See Appendix A: API Error Codes for the error code.
- When there are no errors, err_msg will also be missing by default, i.e., the data area will be empty.
- create_on is the timestamp when the API returns, added in version 3.3.3.59.
