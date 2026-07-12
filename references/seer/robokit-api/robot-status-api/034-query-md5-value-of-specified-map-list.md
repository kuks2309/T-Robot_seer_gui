# Query MD5 Value of Specified Map List

> Source: https://seer-group.feishu.cn/wiki/Xs5lw1uLfiCze6kgRnicNdjCnDh (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **API number**: 1302 (0x0516)
- **Name**: obot_status_mapmd5_req
- **Description**: Map MD5 inquiry
- **JSON data area**: See table below

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| map_names | array[string] | list of map need to be queried, ensure that all the maps in the list exist in the robot | NO |

### Request Example

```
// {'map_names': ['default.smap']}
5A 01 00 01 00 00 00 1F 05 16 00 00 00 00 00 00 
7B 22 6D 61 70 5F 6E 61 6D 65 73 22 3A 20 5B 22 
64 65 66 61 75 6C 74 2E 73 6D 61 70 22 5D 7D
```

## Response

- **API number**: 11302 (0x2C26)
- **Name**: robot_status_mapmd5_res
- **Description**: response of map MD5 inquiry
- **JSON data area**: See table below

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| map_info | array[object] | The MD5 value and name of the map, see below for an example of the data | YES |
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

### Response Example

```json
{
  "create_on": "2021-04-20T17:20:58.704Z",
  "map_info": [
    {
      "md5": "9cffdb59dd1f7adc4c41fb425f4abdb2",
      "name": "default.smap"
    }
  ],
  "ret_code": 0
}
```
