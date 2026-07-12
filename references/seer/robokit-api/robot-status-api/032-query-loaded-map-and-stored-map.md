# Query Loaded Map and Stored Map

> Source: https://seer-group.feishu.cn/wiki/OLEWwQ6xviAlmgkcODIcFkHLnrd (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Number**: 1300 (0x0514)
- **Name**: robot_status_map_req
- **Description**: Query the maps loaded by the robot and the stored maps
- **JSON Data Area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 05 14 00 00 00 00 00 00
```

## Response

- **Number**: 11300 (0x2C24)
- **Name**: robot_status_map_res
- **Description**: Response for querying the map loaded by the robot and the stored map
- **JSON Data Area**: See the table below

| Field Name | Type | Description | Can be defaulted |
|---|---|---|---|
| current_map | string | Currently loaded map | Yes |
| current_map_md5 | string | MD5 value of the currently loaded map | Yes |
| maps | array[string] | An array consisting of all map names stored on the robot | Yes |
| map_files_info | array[json] | Map information array, including map name, map size, and last modified timestamp | Yes (added in 3.4.6) |
| ret_code | number | API Error Code | Yes |
| create_on | string | API Upload Timestamp | Yes |
| err_msg | string | Error message | Yes |

### Response Example

```json
{
  "create_on": "2024-02-01T13:45:25.905+0800",
  "current_map": "CDD14-2",
  "current_map_md5": "164e4c8a36448afa2250bc2fd2da041f",
  "map_files_info": [{
    "modified": "2023-10-17 14:01:53",
    "name": "CDD14-2.smap",
    "size": 4830450
  },
  {
    "modified": "2023-03-09 14:53:38",
    "name": "Hairou_L0910wms_1_1.smap",
    "size": 283894
  },
  {
    "modified": "2022-11-08 15:14:12",
    "name": "bk_default_202208101736_1.smap.smap",
    "size": 29236927
  },
  {
    "modified": "2023-10-13 15:54:59",
    "name": "default.smap",
    "size": 16972
  },
  {
    "modified": "2022-09-22 17:31:56",
    "name": "default.test.1.2.6.smap",
    "size": 542650
  },
  {
    "modified": "2022-08-09 17:13:58",
    "name": "festo.smap",
    "size": 30399837
  },
  {
    "modified": "2022-07-15 11:53:10",
    "name": "festo_2.smap",
    "size": 30399812
  },
  {
    "modified": "2022-09-09 16:24:53",
    "name": "test_1.smap",
    "size": 6318814
  }],
  "maps": ["CDD14-2", "Hairou_L0910wms_1_1", "bk_default_202208101736_1.smap", "default", "default.test.1.2.6", "festo", "festo_2", "test_1"],
  "ret_code": 0
}
```
