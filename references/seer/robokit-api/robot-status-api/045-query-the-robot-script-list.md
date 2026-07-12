# Query the robot script list

> Source: https://seer-group.feishu.cn/wiki/SIAhw7F6liktpzkYaPpcgf2wn3e (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Number**: 1506 (0x05E2)
- **Name**: robot_status_script_info_req
- **Description**: Query the robot script list
- **JSON Data Area**: See the table below

| Field Name | Type | Description | Can be defaulted |
|---|---|---|---|
| type | string | The type of robot script, "module" = institutional script, "genetic" = generic script | No |

### Request Example

The following represents the query robot mechanism script list

```json
{
  "type": "module"
}
```

## Response

- **Number**: 11506 (0x2CF2)
- **Name**: robot_status_script_info_res
- **Description**: Response of querying the robot script list
- **JSON Data Area**: See below

| Field Name | Type | Description | Can be defaulted |
|---|---|---|---|
| list | object array | is a JSON array of the script list, with each script information being a JSON object. It includes the script `md5: string`, the relative path of the script `relative_path: string`, the script type `type: string`. See the example for details. | Yes |
| ret_code | number | API Error Code | Yes |
| create_on | string | API Upload Timestamp | Yes |
| err_msg | string | Error Message | Yes |

### Response Example

```json
{
  "create_on": "2022-11-07T13:24:42.222Z",
  "list": [{
    "md5": "c37f5c383ecd80874e9e4a5431d93849",
    // script md5
    "relative_path": "crc.py",
    // script relative path
    "type": "module"  // script type
  },
  {
    "md5": "d3898d6848a49eba38ac1f65b8cdbb37",
    "relative_path": "ctuNoBlock.py",
    "type": "module"
  },
  {
    "md5": "d1537d9d1a1897b760814b16d7a5c192",
    "relative_path": "params/ctuNoBlock.json",
    "type": "module"
  }],
  "ret_code": 0
}
```
