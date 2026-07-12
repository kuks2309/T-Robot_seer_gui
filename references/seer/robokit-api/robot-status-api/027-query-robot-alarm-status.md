# Query Robot Alarm Status

> Source: https://seer-group.feishu.cn/wiki/DBjuw8GfKicYgukXIz5ch7axnDh (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **API number**: 1050 (0x041A)
- **Name**: robot_status_alarm_req
- **Description**: Robot alarm status inquiry
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 04 1A 00 00 00 00 00 00
```

## Response

- **API number**: 11050 (0x2B2A)
- **Name**: robot_status_alarm_res
- **Description**: Response of robot dispatching status inquiry
- **JSON data area**: See table below

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| fatals | array[object] | Fatal alarm array, all Fatal alarms will appear in the data, see the object format below. | Yes |
| errors | array[object] | Error alarm array, all Error alarms will appear in the data, see the object format below. | Yes |
| warnings | array[object] | Warning alarm array, all Warning alarm will appear in the data, the object format is described below. | Yes |
| notices | array[object] | Notice alarm array, all Warning alarm will appear in the data, the object format is described below. | Yes |
| ret_code | number | API error code | Yes |
| create_on | string | API upload timestamp | Yes |
| err_msg | string | Error message | Yes |

### Alarm code object format

| Field name | Type | Description | Can default |
|---|---|---|---|
| < Alarm code itself > | int | < Alarm code itself >: The key is the alarm code, and the corresponding value is the number of seconds elapsed from Thu Jan 01 08:00:00 1970 to the generation of the alarm code. | No |
| desc | string | Alarm code, corresponding English description | No |
| times | int | Alarm code, number of occurrences | No |
| describe | string | Alarm code, description of the solution; > 3.4.6.9 | No |
| method | string | Alarm code, specific solutions; > 3.4.6.9 | No |
| reason | string | Reasons why the alarm code may appear; > 3.4.6.9 | No |

Note: describe, method, and reason were added in versions after the 3.4.6.9 version.

```json
// The key is the alarm code, and the corresponding value represents the number of seconds elapsed since Thu Jan 01 08:00:00 1970 until the alarm code was triggered. The "desc" is the English description of the error code, and "times" indicates the number of occurrences.
{
    "52900":1697435489,
    "desc":"[2023-10-16T13:51:29.803+0800] third-party error: from aaaaaaaa",
    "describe":"third-party error",
    "method":"",
    "reason":"",
    "times":12
}
```

### Response Example

```json
{
  "fatals": [
    {
      "50000": 1497698400,
      "desc": "xxxxx",
      "times": 1
    }
  ],
  "errors": [
    {
      "52201": 1497698402,
      "desc": "xxxxx",
      "times": 1
    },
    {
      "52118": 1497698404,
      "desc": "xxxxx",
      "times": 1
    }
  ],
  "warnings": [
    {
      "54003": 1497698405,
      "desc": "xxxxx",
      "times": 1
    }
  ],
  "notices": [
    {
      "56000": 1497698505,
      "desc": "xxxxx",
      "times": 20
    }
  ]
}
```
