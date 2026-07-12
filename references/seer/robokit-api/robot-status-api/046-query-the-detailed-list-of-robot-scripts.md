# Query the detailed list of robot scripts

> Source: https://seer-group.feishu.cn/wiki/JxoQwpBgTiFI8UkJZ7nc9DJ4nxf (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Number**: 1507 (0x05E3)
- **Name**: robot_status_script_detailslist_req
- **Description**: Query the detailed list of robot scripts
- **JSON Data Area**: See the table below

| Field Name | Type | Description | Can be defaulted |
|---|---|---|---|
| type | string | The type of robot script, "module" = institutional script, "genetic" = generic script | No |

> Currently, the default_args and description in the response are only valid for institutional scripts

### Request Example

The following represents the query for the detailed list of robot agency scripts

```json
{
        "type": "module"
}
```

## Response

- **Number**: 11507 (0x2CF3)
- **Name**: robot_status_script_detailslist_res
- **Description**: Response for querying the detailed list of robot scripts
- **JSON Data Area**: See below

| Field Name | Type | Description | Can be defaulted |
|---|---|---|---|
| list | object array | is a JSON array of the script list, with each script information being a JSON object. It includes the script `md5: string`, the relative path of the script `name: string`, the default parameters of the script `default_args: json`, the script description `description: string`. See the example for details. | Yes |
| ret_code | number | API Error Code | Yes |
| create_on | string | API Upload Timestamp | Yes |
| err_msg | string | Error Message | Yes |

> Note that if the parameter description and script description contain Chinese characters, the Chinese characters in the response will be converted into Unicode-encoded strings, which require the user to manually convert them back to the original text.

### Response Example

```json
{
  "create_on": "2022-11-07T13:47:08.338Z",
  "list": [{
    "default_args": {
      "move_task_list": {
        "tips": "\u4efb\u52a1",
        // unicode：task
        "type": "json",
        "unit": "",
        "value": ""
      }
    },
    "description": "this is the description for this script",
    "md5": "17e33f63b7dc51337b6d7d3a5ca10ab4",
    "name": "syspy/addMoveTaskList.py"
  }],
  "ret_code": 0
}
```
