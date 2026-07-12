# Query sensor information

> Source: https://seer-group.feishu.cn/wiki/TN5aw3IbFi66VQkHefhcaClNnWb (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Number**: 1105 (0x042551)
- **Name**: robot_status_sensors_data_req
- **Description**: Query sensor information
- **JSON Data Area**: See the table below

| Field Name | Type | Description | Defaultable |
|---|---|---|---|
| sensors | json | Sensor List | No |

Content of the sensors field:

| Field Name | Type | Description | Defaultable |
|---|---|---|---|
| depth_cameras | json array | Depth Camera List | No |

### Request Example

```
5A 01 00 00 00 00 00 00 04 51 04 51 00 00 00 00
```

```json
{
    "sensors": {
        "depth_cameras": [
            "camera"
        ]
    }
}
```

## Response

- **Number**: 11105 (0x2B61)
- **Name**: robot_status_sensors_data_res
- **Description**: Response for querying sensor information
- **JSON Data Area**: Serialized Message

### Response Example
