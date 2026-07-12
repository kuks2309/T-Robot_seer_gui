# Upload Handle Custom Binding Event

> Source: https://seer-group.feishu.cn/wiki/LE7uwsA4RiQW9MkTKfdc9sYGnSf (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

## Request

- **Code**: 4470 (0x1176)
- **Name**: robot_config_joystick_bind_keymap_req
- **Description**: Upload handle custom binding event
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| keymap | json | Display bindable events and binding results | No |

### Request Example

```json
{
  "bindListPress": { // When the button is pressed
    "B": { // Example shows only one button
      "combination": { // When used in conjunction with the LB enable key
        "action": "noBind",
        // Bind Action
        "actions": { // List, representing bindable actions
          "cancelNavigation": {
            "desc": "Cancel navigation"
          },
          "confirmLoc": {
            "desc": "Confirm location"
          },
          "gotoInitPoint": {
            "desc": "Go to init point"
          },
          "gotoNextPoint": {
            "desc": "Go to next point"
          },
          "gotoPreviousPoint": {
            "desc": "Go to previous point"
          },
          "noBind": {
            "desc": "No bind"
          },
          "pauseOrContinueNavigation": {
            "desc": "Pause or continue navigation"
          },
          "setDI": {
            "desc": "Set DI"
          }
        }
      },
      "single": { // Use buttons separately
        "action": "gotoNextPoint",
        "actions": {
          "cancelNavigation": {
            "desc": "Cancel navigation"
          },
          "confirmLoc": {
            "desc": "Confirm location"
          },
          "gotoInitPoint": {
            "desc": "Go to init point"
          },
          "gotoNextPoint": {
            "desc": "Go to next point"
          },
          "gotoPreviousPoint": {
            "desc": "Go to previous point"
          },
          "noBind": {
            "desc": "No bind"
          },
          "pauseOrContinueNavigation": {
            "desc": "Pause or continue navigation"
          },
          "setDI": {
            "desc": "Set DI"
          }
        }
      }
    }
  },
  "bindListRelease": { //  When the button is lifted
    "B": {
      "combination": {
        "action": "noBind",
        "actions": {
          "cancelNavigation": {
            "desc": "Cancel navigation"
          },
          "confirmLoc": {
            "desc": "Confirm location"
          },
          "gotoInitPoint": {
            "desc": "Go to init point"
          },
          "gotoNextPoint": {
            "desc": "Go to next point"
          },
          "gotoPreviousPoint": {
            "desc": "Go to previous point"
          },
          "noBind": {
            "desc": "No bind"
          },
          "pauseOrContinueNavigation": {
            "desc": "Pause or continue navigation"
          },
          "setDI": {
            "desc": "Set DI"
          }
        }
      },
      "single": {
        "action": "noBind",
        "actions": {
          "cancelNavigation": {
            "desc": "Cancel navigation"
          },
          "confirmLoc": {
            "desc": "Confirm location"
          },
          "gotoInitPoint": {
            "desc": "Go to init point"
          },
          "gotoNextPoint": {
            "desc": "Go to next point"
          },
          "gotoPreviousPoint": {
            "desc": "Go to previous point"
          },
          "noBind": {
            "desc": "No bind"
          },
          "pauseOrContinueNavigation": {
            "desc": "Pause or continue navigation"
          },
          "setDI": {
            "desc": "Set DI"
          }
        }
      }
    }
  },
  "version": 1.01
}
```

## Response

- **Code**: 14021 (0x3886)
- **Name**: robot_config_joystick_bind_keymap_res
- **Description**: Upload handle custom binding event response
- **JSON data area**: see below

| Field name | Type | Description | Can default |
|---|---|---|---|
| ret_code | number | API error code | Yes |
| create_on | string | API upload timestamp | Yes |
| err_msg | string | Error message | Yes |

### Response Example

```json
{
  "create_on": "2024-05-07T13:54:38.796+0800",
  "ret_code": 0
}
```
