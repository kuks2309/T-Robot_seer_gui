# Download Handle Custom Binding Event

> Source: https://seer-group.feishu.cn/wiki/Ay0wwjbSTiDhaPkZ5EmccuSGnlg (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Code**: 1852 (0x073C)
- **Name**: robot_status_joystick_keymap_req
- **Description**: Download handle custom binding event
- **JSON data area**: None

### Request Example

No

## Response

- **Code**: 11852 (0x2E4C)
- **Name**: robot_status_joystick_keymap_res
- **Description**: Download handle custom binding event response
- **JSON data area**: see below

| Field name | Type | Description | Can default |
|---|---|---|---|
| keymap | json | Handle custom binding result | No |
| ret_code | number | API error code | Yes |
| create_on | string | API upload timestamp | Yes |
| err_msg | string | Error message | Yes |

### Response Example

```json
{
  "actions": {
    "cancelNavigation": {
      "desc": "Cancel navigation"
    },
    "confirmLoc": {
      "desc": "Confirm location"
    },
    "getLock": {
      "desc": "Get lock",
      "disable": true
    }
  },
  "bindListRelease": {   // release the button
    "RT": {
      "action": "setDI",
      "args": [4, false]
    }
  },
  "bindListPress": {   // press down the button
    "X": {
      "action": "gotoInitPoint"
    },
    "Y": {
      "action": "cancelNavigation"
    },
    "RT": {
      "action": "setDI",
      "args": [4, true]
    }
  },
  "create_on": "2023-10-12T17:33:17.130+0430",
  "ret_code": 0
}
```
