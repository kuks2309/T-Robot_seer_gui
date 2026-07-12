# Query Robot I/O Status

> Source: https://seer-group.feishu.cn/wiki/S6D7wPaG4i58IZklekhcdZGfnhf (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **API number**: 1013 (0x03F5)
- **Name**: robot_status_io_req
- **Description**: Robot I/O status inquiry
- **JSON data area**: None

### Request Example

```
5A 01 00 01 00 00 00 00 03 F5 00 00 00 00 00 00
```

## Response

- **API number**: 11013 (0x2B05)
- **Name**: robot_status_io_res
- **Description**: Response of robot I/O status inquiry
- **JSON data area**: See table below.

| Field name | Type | Description | Whether Default |
|---|---|---|---|
| DI | array[Object] | id: corresponding id number<br>source:<br>normal = normal DI<br>virtual = virtual DI<br>modbus = modbus DI<br>status: indicates high or low level<br>true = high level<br>false = low level<br>valid: Whether the corresponding DI is enabled<br>true = enabled<br>false = disabled | YES |
| DO | array[Object] | id: corresponding id number<br>source:<br>normal = normal DO<br>modbus = modbus DO<br>status: indicates high or low level<br>true = high level<br>false = low level | YES |
| ret_code | number | API error code | YES |
| create_on | string | API upload timestamp | YES |
| err_msg | string | Error message | YES |

### Response Example

```json
{
  "DI": [
    {
      "id": 0,
      "source": "normal",
      "status": true,
      "valid": true
    },
    {
      "id": 1,
      "source": "normal",
      "status": true,
      "valid": true
    },
    {
      "id": 2,
      "source": "normal",
      "status": true,
      "valid": false
    },
    {
      "id": 3,
      "source": "normal",
      "status": true,
      "valid": true
    },
    {
      "id": 4,
      "source": "normal",
      "status": false,
      "valid": true
    },
    {
      "id": 5,
      "source": "normal",
      "status": true,
      "valid": true
    },
    {
      "id": 6,
      "source": "normal",
      "status": true,
      "valid": true
    },
    {
      "id": 7,
      "source": "normal",
      "status": true,
      "valid": true
    },
    {
      "id": 8,
      "source": "normal",
      "status": true,
      "valid": true
    },
    {
      "id": 9,
      "source": "virtual",
      "status": true,
      "valid": true
    }
  ],
  "DO": [
    {
      "id": 0,
      "source": "normal",
      "status": true
    },
    {
      "id": 1,
      "source": "normal",
      "status": true
    },
    {
      "id": 2,
      "source": "normal",
      "status": true
    },
    {
      "id": 3,
      "source": "normal",
      "status": true
    },
    {
      "id": 4,
      "source": "normal",
      "status": true
    },
    {
      "id": 5,
      "source": "normal",
      "status": true
    },
    {
      "id": 6,
      "source": "normal",
      "status": true
    }
  ],
  "ret_code": 0
}
```
