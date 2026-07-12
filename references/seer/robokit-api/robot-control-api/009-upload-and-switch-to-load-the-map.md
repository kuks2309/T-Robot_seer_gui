# Upload and switch to load the map

> Source: https://seer-group.feishu.cn/wiki/H7igw5aRCivWAKk3wkDcxkpun6c (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Control API

## Request

- **Number**: 2025 (0x07E9)
- **Name**: robot_control_upload_and_loadmap_req
- **Description**: Upload and switch to load the map
- **JSON Data Area**: See Below

When uploading a 2D map, the content in the data area is the entire map in JSON format. For details on the map format, please refer to Appendix C: Map Format.
When uploading a 3D map, the content in the data area is a Compressed Packet. For details on the map format, please refer to 3D Map Format.

After parsing the map as valid, it will update the current_map in the status query to the new map, and after completing the response, switch the map loading status to "Map Loaded Successfully".

### Request Example

> Note: An embedded element on the original page could not be exported (viewable only in Feishu Docs).

## Response

- **Number**: 12025 (0x2EF9)
- **Name**: robot_control_upload_and_loadmap_res
- **Description**: Response for uploading and switching to load a map
- **JSON Data Area**: See the table below

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| ret_code | number | API Error Code | Yes |
| create_on | string | API Upload Timestamp | Yes |
| err_msg | string | Error Message | Yes |

### Response Example

```json
{
  "create_on": "2022-03-07T14:56:33.617Z",
  "ret_code": 0
}
```
