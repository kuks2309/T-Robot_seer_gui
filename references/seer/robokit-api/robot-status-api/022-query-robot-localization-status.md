# Query Robot Localization Status

> Source: https://seer-group.feishu.cn/wiki/EqyHwIHSQi667wk8QBgcTimlntG (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Number**: 1021 (0x03FD)
- **Name**: robot_status_reloc_req
- **Description**: Query the current positioning status of the robot
- **JSON Data Area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 03 FD 00 00 00 00 00 00
```

## Response

- **Number**: 11021 (0x2B0D)
- **Name**: robot_status_reloc_res
- **Description**: Response for querying the current positioning status of the robot
- **JSON Data Area**: See the table below

If there are Attribute–Value Pairs in the JSON Object of the response data area that are not mentioned in the API, they can be directly ignored without the need to concern about their meanings, and this will not be repeated below.

| Field Name | Type | Description | Defaultable |
|---|---|---|---|
| reloc_status | number | 0 = RELOC_INIT (Relocation Initialization in Progress)<br>1 = RELOC_SUCCESS (Relocation Successful)<br>2 = RELOC_RELOCING (Relocating) | Yes |
| ret_code | number | API Error Code | Yes |
| create_on | string | API Upload Timestamp | Yes |
| err_msg | string | Error Message | Yes |

Note:
Positioning Status (1021) is used to indicate whether the current positioning status of the robot is correct. For versions prior to 3.4.6.1800, if the positioning status is 3 = COMPLETED, it indicates that repositioning has been completed but the user has not confirmed it. At this time, confirmation or repositioning needs to be performed through (2003). After the user confirms that the positioning is correct, the positioning status will change to SUCCESS

### Response Example

```json
{
  "reloc_status": 1
}
```
