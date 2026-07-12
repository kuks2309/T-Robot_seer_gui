# Robotic Arm Teaching Panel Control

> Source: https://seer-group.feishu.cn/wiki/H643w0tcoiiRpokieMlcJ1VCnV7 (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Code**: 1674 (0x068A)
- **Name**: robot_status_armoperation_req
- **Description**: Robot arm teaching panel control
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| type | string | Robot arm teaching panel control type:<br>power_on = power up<br>power_off = power down<br>break_release = release brake<br>Shutdown = shutdown<br>unlock_protective_stop = release of protective stop<br>gripper_operation = control the opening and closing of the gripper | No |
| value | int | The degree of opening and closing of the jaw, [0,100], int type. It only takes effect when type is gripper_operation. | No |

### Request Example

Power on the teaching device

```json
{
    "type": "power_on"
}
```

## Response

- **Code**: 11674 (0x2D9A)
- **Name**: robot_status_armoperation_res
- **Description**: Robot arm teaching panel control response
- **JSON data area**: see table below

| Field name | Type | Description | Can default |
|---|---|---|---|
| ret_code | number | API error code | Yes |
| create_on | string | API upload timestamp | Yes |
| err_msg | string | Error message | Yes |

### Response Example

```json
{
  "19204": 1,
  "19205": 0,
  "19206": 0,
  "19207": 0,
  "19210": 0,
  "19204_ip": [
    "192.168.9.6:4909"
  ],
  "19205_ip": [],
  "19206_ip": [],
  "19207_ip": [],
  "19210_ip": [],
  "19301_ip": [],
  "3DTAG_slam_status": false,
  "DI": [
    {
      "id": 10,
      "source": "virtual",
      "status": false,
      "valid": true
    },
    {
      "id": 7,
      "source": "virtual",
      "status": false,
      "valid": true
    },
    {
      "id": 6,
      "source": "virtual",
      "status": false,
      "valid": true
    },
    {
      "id": 1,
      "source": "virtual",
      "status": false,
      "valid": true
    },
    {
      "id": 0,
      "source": "virtual",
      "status": false,
      "valid": true
    },
    {
      "id": 2,
      "source": "virtual",
      "status": false,
      "valid": true
    },
    {
      "id": 3,
      "source": "virtual",
      "status": false,
      "valid": true
    },
    {
      "id": 4,
      "source": "virtual",
      "status": false,
      "valid": true
    },
    {
      "id": 5,
      "source": "virtual",
      "status": false,
      "valid": true
    }
  ],
  "DO": [
    {
      "id": 1,
      "source": "",
      "status": false
    },
    {
      "id": 0,
      "source": "",
      "status": true
    },
    {
      "id": 21,
      "source": "",
      "status": false
    },
    {
      "id": 19,
      "source": "",
      "status": true
    },
    {
      "id": 2,
      "source": "",
      "status": false
    },
    {
      "id": 3,
      "source": "",
      "status": false
    },
    {
      "id": 20,
      "source": "",
      "status": true
    }
  ],
  "MAC": "",
  "WLANMAC": "",
  "acc_x": 0,
  "acc_y": 0,
  "acc_z": 0,
  "advance_regions": [],
  "angle": -3.1115,
  "ap_addr": "",
  "area_ids": [],
  "auto_charge": false,
  "battery_cycle": 0,
  "battery_level": 1,
  "battery_temp": 0,
  "battery_user_data": "",
  "block_x": 8.4287,
  "block_y": 5.9095,
  "blocked": false,
  "brake": false,
  "calib_status": {
    "desc": "{\"desc\":\"No calibration task\",\"log\":[\"[2024-05-07T09:57:19.975Z] Read model params as the CalibrationTask plugin started\"]}",
    "status": 0
  },
  "charging": false,
  "confidence": 0.7753,
  "containers": [],
  "controller_humi": 0,
  "controller_temp": 0,
  "controller_voltage": 0,
  "correction_errs": [],
  "create_on": "2024-05-07T09:59:15.072+0800",
  "current": -1,
  "current_ip": "",
  "current_lock": {
    "locked": false
  },
  "current_map": "20240403144208349-3D",
  "current_map_entries": [
    {
      "md5": "10530f89576b2206bbfcce094c319df8",
      "name": "20240403144208349-3D"
    }
  ],
  "current_map_md5": "10530f89576b2206bbfcce094c319df8",
  "current_station": "LM1",
  "current_submaps": [],
  "detect_skid": false,
  "di_max_node": 0,
  "dispatch_mode": 0,
  "do_max_node": 0,
  "driver_emc": false,
  "electric": false,
  "emergency": false,
  "errors": [],
  "fatals": [],
  "finished_path": [],
  "force_devices": [],
  "goods_region": {
    "name": "",
    "point": []
  },
  "head": 0.52,
  "hook_angle": 0,
  "hook_clamping_state": false,
  "hook_emc": false,
  "hook_enable": false,
  "hook_error_code": 0,
  "hook_height": 0,
  "hook_isFull": false,
  "hook_mode": false,
  "hook_state": 0,
  "imu_header": {
    "data_nsec": "67492186066888",
    "frame_id": "/imu",
    "pub_nsec": "67492186122302",
    "seq": "0"
  },
  "in_forbidden_area": false,
  "is_stop": true,
  "jack_emc": false,
  "jack_enable": false,
  "jack_error_code": 0,
  "jack_height": 0,
  "jack_isFull": false,
  "jack_load_times": 0,
  "jack_mode": false,
  "jack_speed": 0,
  "jack_state": 0,
  "joystick_state": 0,
  "lasers": [
    {
      "beams": [
        {
          "angle": -172.647,
          "dist": 23.629,
          "rssi": 100,
          "valid": true
        },
        {
          "angle": -172.26,
          "dist": 22.671,
          "rssi": 100,
          "valid": true
        },
        {
          "angle": -171.744,
          "dist": 21.51,
          "rssi": 100,
          "valid": true
        },
        // ...ellipsis
      ],
      "device_info": {
        "device_name": "laser",
        "max_angle": 90,
        "max_range": 100,
        "min_angle": -180,
        "pub_step": 0.5,
        "real_step": 0.5,
        "scan_freq": 50
      },
      "header": {
        "data_nsec": "67492186066888",
        "frame_id": "laser",
        "pub_nsec": "67492186474172"
      },
      "install_info": {
        "upside": true,
        "x": 0.37,
        "y": 0.25,
        "yaw": 90
      },
      "use_forLoc": true
    }
  ],
  "last_station": "",
  "loadmap_status": 1,
  "loc_method": 0,
  "loc_state": 0,
  "manualBlock": true,
  "manual_charge": false,
  "max_charge_current": 0,
  "max_charge_voltage": 0,
  "mode": 0,
  "model_md5": "1ce75c6efbdaecf67349f6d7af011215",
  "motor_info": [
    {
      "calib": true,
      "can_id": 1,
      "can_router": 1,
      "current": 1,
      "emc": false,
      "encoder": 0,
      "err": false,
      "error_code": 0,
      "follow_err": false,
      "motor_name": "motor1",
      "passive": false,
      "position": 0,
      "raw_position": 0,
      "speed": 0,
      "stop": false,
      "temperature": 1,
      "type": 0,
      "voltage": 0
    },
    {
      "calib": true,
      "can_id": 2,
      "can_router": 1,
      "current": 1,
      "emc": false,
      "encoder": 0,
      "err": false,
      "error_code": 0,
      "follow_err": false,
      "motor_name": "motor",
      "passive": false,
      "position": 0,
      "raw_position": 0,
      "speed": 0,
      "stop": false,
      "temperature": 1,
      "type": 0,
      "voltage": 0
    }
  ],
  "motor_steer_angles": [],
  "move_status_info": "{\"currentBlockId\":\"\",\"info\":\"\",\"objectFile\":\"\",\"require\":null}",
  "nearest_obstacles": [],
  "notices": [],
  "odo": 123.756,
  "path": [],
  "peripheral_data": [],
  "pgvs": [],
  "pitch": 0,
  "point_cloud": null,
  "qw": 0,
  "qx": 0,
  "qy": 0,
  "qz": 0,
  "r_spin": 0,
  "r_steer": 0,
  "r_steer_angles": [
    0
  ],
  "r_vx": 0,
  "r_vy": 0,
  "r_w": 0,
  "radius": 0,
  "ref_pos": null,
  "reliabilities": [],
  "reloc_status": 3,
  "removed_regions": [],
  "ret_code": 0,
  "rfids": [],
  "robot_note": "",
  "robot_region": {
    "name": "",
    "point": [
      {
        "x": 12.010277865965243,
        "y": 4.921966486734959
      },
      {
        "x": 13.009824161055185,
        "y": 4.952086313626422
      },
      {
        "x": 12.988740282231161,
        "y": 5.651768720189382
      },
      {
        "x": 11.989193987141219,
        "y": 5.621648893297919
      }
    ]
  },
  "roll": 0,
  "roller_emc": false,
  "roller_enable": false,
  "roller_error_code": 0,
  "roller_isFull": false,
  "roller_mode": false,
  "roller_speed": 0,
  "roller_state": 0,
  "rot_off_x": 0,
  "rot_off_y": 0,
  "rot_off_z": 0,
  "rot_x": 0,
  "rot_y": 0,
  "rot_z": 0,
  "rssi": 0,
  "running_status": 0,
  "script_res": "",
  "script_status": 0,
  "shape": 1,
  "similarity": 0,
  "slam_status": 0,
  "slow_path": {
    "name": "",
    "point": []
  },
  "slowed": false,
  "soft_emc": false,
  "spin": 0,
  "src_release": false,
  "ssid": "",
  "steer": 0,
  "steer_angles": [
    0
  ],
  "stop_path": {
    "name": "",
    "point": []
  },
  "tag_3DTAG": "{}",
  "tail": 0.48,
  "target_dist": 0,
  "target_id": "",
  "target_label": "",
  "target_point": [
    0,
    0,
    0
  ],
  "target_x": 0,
  "target_y": 0,
  "task_status": 0,
  "task_type": 0,
  "tasklist_status": {
    "actionGroupId": 0,
    "actionIds": [],
    "loop": false,
    "taskId": 0,
    "taskListName": "",
    "taskListStatus": 0
  },
  "time": 109688,
  "today_odo": 0,
  "today_time": 109688,
  "total_time": 206600941,
  "tracking_status": 0,
  "transparent_data": {},
  "ultrasonic_nodes": [],
  "unfinished_path": [],
  "update_reason": 0,
  "user_objects": [],
  "vehicle_id": "AMB-01",
  "voltage": 1,
  "vx": 0,
  "vy": 0,
  "w": 0,
  "warnings": [],
  "width": 0.7,
  "x": 12.5195,
  "y": 5.2875,
  "yaw": -3.1114682707003714
}
```
