# Get the Current Calibration Result

> Source: https://seer-group.feishu.cn/wiki/ZPAhwGeQ4iRsQwkFC8WcxUDqn3g (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Other API

## Request

- **Code**: 6112
- **Name**: ROBOT_OTHER_CALIB_RESULT_REQ
- **Description**: Get the current calibration result
- **JSON data area**: None

### Request Example

No

## Response

- **Code**: 16112
- **Name**: ROBOT_OTHER_CALIB_RESULT_RES
- **Description**: Get the response of the current calibration result
- **JSON data area**: see table below

```json
{
  "deviceTypes": [{
    "name": "locCamera",
    // device type
    "devices": [{
      "name": "locCamera",
      // device name
      "isDisplay": true,
      "isEnabled": true,
      "deviceParams": [{
        "key": "basic",
        "type": "arrayParam",
        "arrayParam": {
          "params": [{
            "key": "x",
            "type": "double",
            "doubleValue": 0.30000000000000193 // Calibration value of parameter "x"
          },
          {
            "key": "y",
            "type": "double",
            "doubleValue": -0.80000000000000315 // Calibration value of parameter "y"
          },
          {
            "key": "yaw",
            "type": "double",
            "doubleValue": 5.6937172085437471 // Calibration value of parameter "yaw"
          }]
        }
      }]
    }]
  }]
}
```

> Note: The current calibration result only has a value at the moment when the calibration ends, and the rest is empty. The specific meaning of the response data needs to see the definition of Google :: protobuf :: util :: Message To Json String
