# End SLAM

> Source: https://seer-group.feishu.cn/wiki/KuhMwtqcBic2HEk1a2tcvd78ngd (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

## Request

- **API number**: 6101 (0x17D5)
- **Name**: robot_other_endslam_req
- **Description**: End SLAM.
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 17 D5 00 00 00 00 00 00
```

## Response

- **API number**: 16101 (0x3EE5)
- **Name**: robot_other_endslam_res
- **Description**: Response of ending SLAM
- **JSON data area**: See table below.

| Field Name | Type | Description | Whether Default |
|---|---|---|---|
| real_time | bool | Whether to enable the real-time data transfer | YES |
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

### Response Example

```json
{
  "real_time": true,
  "ret_code": 0
}
```

```
5A 01 00 01 00 00 00 1F 3E E5 17 D5 00 00 00 00
7B 22 72 65 61 6C 5F 74 69 6D 65 22 3A 74 72 75 
65 2C 22 72 65 74 5F 63 6F 64 65 22 3A 30 7D
```
