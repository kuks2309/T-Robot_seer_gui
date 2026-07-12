# API Overview

> Source: https://seer-group.feishu.cn/wiki/ACmiwbkpBilQ0bkmOR2cJ2Lenvf (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API

> Note: In the original wiki this page is a Feishu Bitable (interactive database table) indexing all API records. It is exported here as static markdown tables, grouped by API category.

## Robot Status API

| API | Number | Message Name | Description | Label |
|---|---|---|---|---|
| Query Storage Bin Information Seen by Robot | 1803 | robot_status_bins_req | Query Storage Bin Information Seen by Robot |  |
| Query Robot Information | 1000 | robot_status_info_req | Query Robot Information |  |
| Query Robot Running Information | 1002 | robot_status_run_req | Query Robot Running Information |  |
| Query Robot Location | 1004 | robot_status_loc_req | Query Robot Location |  |
| Query Robot Speed | 1005 | robot_status_speed_req | Query Robot Speed |  |
| Query Robot Blocked Status | 1006 | robot_status_block_req | Query Robot Blocked Status |  |
| Query Robot Encoder Status | 1018 | robot_status_encoder_req | Query Robot Encoder Status |  |
| Query Robot Battery Status | 1007 | robot_status_battery_req | Query Robot Battery Status |  |
| Query Modbus Data | 1071 | robot_status_modbus_req | Query Modbus Data |  |
| Query Robot Motor Status | 1040 | robot_status_motor_req | Query Robot Motor Status |  |
| Query Robot Laser Status | 1009 | robot_status_laser_req | Query Robot Laser Status |  |
| Query Scanning Status of Robot | 1025 | robot_status_slam_req | Query Scanning Status of Robot | Map |
| Query Robot Area Status | 1011 | robot_status_area_req | Query Robot Area Status |  |
| Query Robot Estop Status | 1012 | robot_status_emergency_req | Query Robot Estop Status |  |
| Query Robot I/O Status | 1013 | robot_status_io_req | Query Robot I/O Status |  |
| Query Robot IMU Data | 1014 | robot_status_imu_req | Query Robot IMU Data |  |
| Query Robot RFID Data | 1015 | robot_status_rfid_req | Query Robot RFID Data |  |
| Query Robot Ultrasonic Status | 1016 | robot_status_ultrasonic_req | Query Robot Ultrasonic Status |  |
| Query Robot PGV Data | 1017 | robot_status_pgv_req | Query Robot PGV Data |  |
| Query Robot Navigation Status | 1020 | robot_status_task_req | Query Robot Navigation Status |  |
| Query Robot Task Status Package | 1110 | robot_status_task_status_package_req | Query Robot Task Status Package |  |
| Query Robot Localization Status | 1021 | robot_status_reloc_req | Query Robot Localization Status |  |
| Query Robot Map Loading Status | 1022 | robot_status_loadmap_req | Query Robot Map Loading Status | Map |
| Query Robot Jacking Status | 1027 | robot_status_jack_req | Query Robot Jacking Status |  |
| Query Robot Fork Status | 1028 | robot_status_fork_req | Query Robot Fork Status |  |
| Query Robot Roller Status | 1029 | robot_status_roller_req | Query Robot Roller Status |  |
| Query Robot Alarm Status | 1050 | robot_status_alarm_req | Query Robot Alarm Status |  |
| Query Batch Data 1 | 1100 | robot_status_all1_req | Query Batch Data 1 |  |
| Query Batch Data 2 | 1101 | robot_status_all2_req | Query Batch Data 2 |  |
| Query Batch Data 3 | 1102 | robot_status_all3_req | Query Batch Data 3 |  |
| Query Robot Current Lock | 1060 | robot_status_current_lock_req | Query Robot Current Lock |  |
| Query Loaded Map and Stored Map | 1300 | robot_status_map_req | Query Loaded Map and Stored Map | Map |
| Query Station Information of Currently Loaded Map | 1301 | robot_status_station_req | Query Station Information of Currently Loaded Map | Map |
| Query MD5 Value of Specified Map List | 1302 | robot_status_mapmd5_req | Query MD5 Value of Specified Map List | Map |
| Query the Path between Any Two Points | 1303 | robot_status_get_path_req | Query the Path between Any Two Points |  |
| Query Robot Support Calibration List | 1509 | ROBOT_STATUS_CALIB_SUPPORT_LIST_REQ | Query Robot Support Calibration List |  |
| Query Robot Calibration Status | 1510 | ROBOT_STATUS_CALIB_STATUS_REQ | Query Robot Calibration Status |  |
| Query Robot Calibration File | 1511 | ROBOT_STATUS_CALIB_DATA_REQ | Query Robot Calibration File |  |
| Query Robot Parameters | 1400 | robot_status_params_req | Query Robot Parameters |  |
| Download the Robot Model File | 1500 | robot_status_model_req | Download the Robot Model File |  |
| Upload the Robot File | 1799 | robot_status_uploadfile_req | Upload the Robot File |  |
| Download the Robot File | 1800 | robot_status_downloadfile_req | Download the Robot File |  |
| Query List of Robot Files | 1798 | robot_status_listfile_req | Query List of Robot Files |  |
| Query List of Robot Scripts | 1506 | robot_status_script_info_req | Query List of Robot Scripts |  |
| Query List of Robot Script Details | 1507 | robot_status_script_detailslist_req | Query List of Robot Script Details |  |
| Query Default Parameters of Robot Script | 1508 | robot_status_script_args_req | Query Default Parameters of Robot Script |  |
| Query Transparent Data | 1900 | robot_status_transparent_data_req | Query Transparent Data |  |
| Calculate Coordinate Transformation of Robotic Arms | 1670 | robot_status_armcalculate_req | Calculate Coordinate Transformation of Robotic Arms |  |
| Query Status of Robotic Arm | 1669 | robot_status_armstatus_req | Query Status of Robotic Arm |  |
| Robotic Arm Motion Control | 1673 | robot_status_armmove_req | Robotic Arm Motion Control |  |
| Robotic Arm binTask | 1671 | robot_status_armtask_req | Robotic Arm binTask |  |
| Robotic Arm Teaching Panel Control | 1674 | robot_status_armoperation_req | Robotic Arm Teaching Panel Control |  |
| Emulation from File Recognition | 1676 | robot_status_recofiles_req | Emulation from File Recognition |  |
| Query the Point Cloud Image of the Currently Recognized Camera | 1675 | robot_status_cloudprojection_req | Query the Point Cloud Image of the Currently Recognized Camera |  |
| Run Start Battery Script | 1901 | robot_status_startbatteryscript_req | Run Start Battery Script |  |
| Stop Robot Battery Script | 1902 | robot_status_stopbatteryscript_req | Stop Robot Battery Script |  |
| Start Ambient Lamp Script | 1903 | robot_status_startdmxscript_req | Start Ambient Lamp Script |  |
| Stop Ambient Lamp Script | 1904 | robot_status_stopdmxscript_req | Stop Ambient Lamp Script |  |
| Query Driver Params | 1750 | robot_status_canframe_req | Query Driver Params |  |
| Query 3D QR Code During Mapping | 1665 | robot_status_3dtag_req | Query 3D QR Code During Mapping |  |
| Query GNSS Connection Status | 1760 | robot_status_gnsscheck_req | Query GNSS Connection Status |  |
| Query List of GNSS Devices | 1761 | robot_status_gnss_list_req | Query List of GNSS Devices |  |
| Query Robot Sound Status | 1850 | robot_status_sound_req | Query Robot Sound Status |  |
| Download Handle Custom Binding Event | 1852 | robot_status_joystick_keymap_req | Download Handle Custom Binding Event |  |

## Robot Control API

| API | Number | Message Name | Description | Label |
|---|---|---|---|---|
| Stop Open Loop Motion | 2000 | robot_control_stop_req | Stop Open Loop Motion |  |
| Confirm Correct Location | 2003 | robot_control_comfirmloc_req | Confirm Correct Location |  |
| Relocation | 2002 | robot_control_reloc_req | Relocation |  |
| Cancel Relocation | 2004 | robot_control_cancelreloc_req | Cancel Relocation |  |
| Open Loop Motion | 2010 | robot_control_motion_req | Open Loop Motion |  |
| Switch Map | 2022 | robot_control_loadmap_req | Switch Map | Map |
| Clear Motor Encoder | 2024 | robot_control_clearmotorencoder_req | Clear Motor Encoder |  |
| Clear Weight Sensor Value | 2026 | robot_control_clear_weightdevvalue_req | Clear Weight Sensor Value |  |
| Upload and Load Map | 2025 | robot_control_upload_and_loadmap_req | Upload and Load Map | Map |

## Robot Navigation API

| API | Number | Message Name | Description | Label |
|---|---|---|---|---|
| Path Navigation | 3051 | robot_task_gotarget_req | Path Navigation |  |
| Designated Path Navigation | 3066 | robot_task_gotargetlist_req | Designated Path Navigation |  |
| Translation | 3055 | robot_task_translate_req | Translation |  |
| Rotation | 3056 | robot_task_turn_req | Rotation |  |
| Circular Motion | 3058 | robot_task_circular_req | Circular Motion |  |
| Enable and Disable Paths | 3059 | robot_task_path_req | Enable and Disable Paths |  |
| Tray Rotation | 3057 | robot_task_spin_req | Tray Rotation |  |
| Pause Navigation | 3001 | robot_task_pause_req | Pause Navigation |  |
| Resume Navigation | 3002 | robot_task_resume_req | Resume Navigation |  |
| Cancel Navigation | 3003 | robot_task_cancel_req | Cancel Navigation |  |
| Query Task Chain | 3101 | robot_tasklist_status_req | Query Task Chain |  |
| Query Robot Task Chain List | 3115 | robot_tasklist_list_req | Query Robot Task Chain List |  |
| Execute Pre-Stored Tasks | 3106 | robot_tasklist_name_req | Execute Pre-Stored Tasks |  |
| Get Navigation Path | 3053 | robot_task_target_path_req | Get Navigation Path |  |
| Clear Specified Path Navigation | 3067 | robot_task_cleartargetlist_req | Clear Specified Path Navigation |  |
| Clear Specified Navigation Path with Task ID | 3068 | robot_task_safeclearmovements_req | Clear Specified Navigation Path with Task ID |  |

## Robot Configuration API

| API | Number | Message Name | Description | Label |
|---|---|---|---|---|
| Load Map to Robot | 4010 | robot_config_uploadmap_req | Load Map to Robot | Map |
| Preempt Control | 4005 | robot_config_lock_req | Preempt Control |  |
| Release Control | 4006 | robot_config_unlock_req | Release Control |  |
| Configure Ultrasonic | 4130 | robot_config_ultrasonic_req | Configure Ultrasonic |  |
| Clear Goods Shape | 4356 | robot_config_clear_goodsshape_req | Clear Goods Shape |  |
| Set Shelf Description File | 4357 | robot_config_set_shelfshape_req | Set Shelf Description File |  |
| Set GNSS to Rover mode | 4462 | robot_config_set_gnss_rover_req | Set GNSS to Rover mode |  |
| Set GNSS Baudrate | 4461 | robot_config_set_gnss_baudrate_req | Set GNSS Baudrate |  |
| Set Driver Params | 4400 | robot_config_send_canframe_req | Set Driver Params |  |
| Reset GNSS Configuration | 4460 | robot_config_reset_gnss_req | Reset GNSS Configuration |  |
| Remove Dynamic Obstacles | 4352 | robot_config_removeobstacle_req | Remove Dynamic Obstacles |  |
| Delete Map in Robot | 4012 | robot_config_removemap_req | Delete Map in Robot | Map |
| Set Robot Params Temporarily | 4100 | robot_config_setparams_req | Set Robot Params Temporarily |  |
| Set Robot Params Permanently | 4101 | robot_config_saveparams_req | Set Robot Params Permanently |  |
| Restore Robot Params | 4102 | robot_config_reloadparams_req | Restore Robot Params |  |
| Configure Robot Push Port | 4091 | robot_config_push_req | Configure Robot Push Port |  |
| Motor Clear Fault | 4151 | robot_config_motor_clear_fault_req | Motor Clear Fault |  |
| Motor Calibration | 4150 | robot_config_motor_calib_req | Motor Calibration |  |
| Upload the Model File to Robot | 4200 | robot_config_model_req | Upload the Model File to Robot |  |
| Download Maps from Robots | 4011 | robot_config_downloadmap_req | Download Maps from Robots | Map |
| Upload Robot Script | 4021 | robot_config_uploadscript_req | Upload Robot Script |  |
| Download Robot Script | 4022 | robot_config_downloadscript_req | Download Robot Script |  |
| Delete Robot Script | 4023 | robot_config_removescript_req | Delete Robot Script |  |
| 3D QR Code Mapping | 4353 | robot_config_3dtagmapping_req | 3D QR Code Mapping | Map |
| Configure DI | 4140 | robot_config_DI_req | Configure DI |  |
| Set up Calibration Process Data | 4201 | ROBOT_CONFIG_CALIB_PUSH_DATA_REQ | Set up Calibration Process Data |  |
| Confirmation of Calibration Data | 4202 | ROBOT_CONFIG_CALIB_CONFIRM_REQ | Confirmation of Calibration Data |  |
| Clear Calibration Data according to Calibration Type | 4203 | ROBOT_CONFIG_CALIB_CLEAR_REQ | Clear Calibration Data according to Calibration Type |  |
| Clear the Robot.cp File | 4209 | ROBOT_CONFIG_CALIB_CLEAR_ALL_REQ | Clear the Robot.cp File |  |
| Set Third-Party Warning | 4802 | robot_config_setwarning_req | Set Third-Party Warning |  |
| Clear Third-Party Warning | 4803 | robot_config_clearwarning_req | Clear Third-Party Warning |  |
| Set Third-Party Error | 4800 | robot_config_seterror_req | Set Third-Party Error |  |
| Clear Robot's All Errors | 4009 | robot_config_clearallerrors_req | Clear Robot's All Errors |  |
| Reset Running Info | 4450 | robot_config_clear_odo_req | Reset Running Info |  |
| Clear Shelf Description File | 4356 | robot_config_clear_goodsshape_req | Clear Shelf Description File |  |
| Clear Third-Party Error | 4801 | robot_config_clearerror_req | Clear Third-Party Error |  |
| Add Dynamic Obstacles (Robot Coordinate System) | 4350 | robot_config_addobstacle_req | Add Dynamic Obstacles (Robot Coordinate System) |  |
| Add Dynamic Obstacles (World Coordinate System) | 4351 | robot_config_addgobstacle_req | Add Dynamic Obstacles (World Coordinate System) |  |
| Upload Handle Custom Binding Event | 4470 | robot_config_joystick_bind_keymap_req | Upload Handle Custom Binding Event |  |

## Other API

| API | Number | Message Name | Description | Label |
|---|---|---|---|---|
| Download Audio Files | 6031 | robot_other_download_audio_req | Download Audio Files |  |
| Upload Audio Files | 6030 | robot_other_upload_audio_req | Upload Audio Files |  |
| Write modbus Data | 6086 | ROBOT_OTHER_SET_MODBUS_REQ | Write modbus Data |  |
| Write Peripheral User-defined Data | 6049 | robot_other_write_peripheral_data_req | Write Peripheral User-defined Data |  |
| Update transparent data | 6900 | robot_other_update_transparent_data_req | Update transparent data |  |
| Storage Bin Detection | 6901 | robot_other_bin_detect_req | Storage Bin Detection |  |
| Stop Fork Motion | 6041 | robot_other_stop_fork_req | Stop Fork Motion |  |
| Stop Playing Audio | 6012 | robot_other_stop_audio_req | Stop Playing Audio |  |
| Soft Estop | 6004 | robot_other_softemc_req | Soft Estop |  |
| Set Virtual DI | 6020 | robot_other_setvdi_req | Set Virtual DI |  |
| Set Relay | 6003 | robot_other_setrelay_req | Set Relay |  |
| Batch Set DO | 6002 | robot_other_setdos_req | Batch Set DO |  |
| Set DO | 6001 | robot_other_setdo_req | Set DO |  |
| Set Charging Relay | 6005 | robot_other_setchargingrelay_req | Set Charging Relay |  |
| Motor Enabling and Disabling | 6201 | robot_other_set_motor_enable_req | Motor Enabling and Disabling |  |
| Set Fork Height | 6040 | robot_other_set_fork_height_req | Set Fork Height |  |
| Roller (belt) Stop | 6067 | robot_other_roller_stop_req | Roller (belt) Stop |  |
| Roller (belt) Left Unload | 6062 | robot_other_roller_left_unload_req | Roller (belt) Left Unload |  |
| Roller (belt) Right Unload | 6064 | robot_other_roller_right_unload_req | Roller (belt) Right Unload |  |
| Roller (belt) Right Roll | 6054 | robot_other_roller_right_roll_req | Roller (belt) Right Roll |  |
| Roller (belt) Right Pre-Load | 6066 | robot_other_roller_right_pre_load_req | Roller (belt) Right Pre-Load |  |
| Roller (belt) Right Load | 6063 | robot_other_roller_right_load_req | Roller (belt) Right Load |  |
| Roller (belt) Left Roll | 6053 | robot_other_roller_left_roll_req | Roller (belt) Left Roll |  |
| Roller (belt) Inverse Left and Right | 6068 | robot_other_roller_left_right_inverse_req | Roller (belt) Inverse Left and Right |  |
| Roller (belt) Left Pre-Load | 6065 | robot_other_roller_left_pre_load_req | Roller (belt) Left Pre-Load |  |
| Roller (belt) Left  Load | 6061 | robot_other_roller_left_load_req | Roller (belt) Left  Load |  |
| Roller (belt) Front Unload | 6056 | robot_other_roller_front_unload_req | Roller (belt) Front Unload |  |
| Roller (belt) Front Roll | 6051 | robot_other_roller_front_roll_req | Roller (belt) Front Roll |  |
| Roller (belt) Front Pre-Load | 6057 | robot_other_roller_front_pre_load_req | Roller (belt) Front Pre-Load |  |
| Roller (belt) Front Load | 6055 | robot_other_roller_front_load_req | Roller (belt) Front Load |  |
| Roller (belt) Inverse Front and Back | 6069 | robot_other_roller_front_back_inverse_req | Roller (belt) Inverse Front and Back |  |
| Roller (belt) Back Unload | 6059 | robot_other_roller_back_unload_req | Roller (belt) Back Unload |  |
| Roller (belt) Back Roll | 6052 | robot_other_roller_back_roll_req | Roller (belt) Back Roll |  |
| Roller (belt) Back Pre-Load | 6060 | robot_other_roller_back_pre_load_req | Roller (belt) Back Pre-Load |  |
| Roller (belt) Back Load | 6058 | robot_other_roller_back_load_req | Roller (belt) Back Load |  |
| Resume Audio | 6011 | robot_other_resume_audio_req | Resume Audio |  |
| Clear Cargo Status | 6080 | robot_other_reset_cargo_req | Clear Cargo Status |  |
| Play Audio | 6000 | robot_other_play_audio_req | Play Audio |  |
| Pause Audio | 6010 | robot_other_pause_audio_req | Pause Audio |  |
| Jacking Unload | 6071 | robot_other_jack_unload_req | Jacking Unload |  |
| Jacking Stop | 6072 | robot_other_jack_stop_req | Jacking Stop |  |
| Jacking Height | 6073 | robot_other_jack_set_height_req | Jacking Height |  |
| Jacking Load | 6070 | robot_other_jack_load_req | Jacking Load |  |
| Hook Unload | 6083 | robot_other_hook_unload_req | Hook Unload |  |
| Hook Load | 6082 | robot_other_hook_load_req | Hook Load |  |
| Start Calibration | 6110 | ROBOT_OTHER_CALIBRATE_REQ | Start Calibration |  |
| Cancel Calibration | 6111 | ROBOT_OTHER_ENDCALIBRATE_REQ | Cancel Calibration |  |
| Get the Current Calibration Result | 6112 | ROBOT_OTHER_CALIB_RESULT_REQ | Get the Current Calibration Result |  |
| Get the Current Calibration Result | 6115 | robot_other_calib_allinone2_req | Get the Current Calibration Result |  |
| Start Map Scanning | 6100 | robot_other_slam_req | Start Map Scanning | Map |
| End SLAM | 6101 | robot_other_endslam_req | End SLAM | Map |
| Bind Goods to Containers | 6804 | robot_other_set_container_goods_req | Bind Goods to Containers |  |
| Unbind designate goods | 6801 | robot_other_clear_goods_req | Unbind designate goods |  |
| Unbind Goods from Designated Containers | 6802 | robot_other_clear_container_req | Unbind Goods from Designated Containers |  |
| Unbind Goods from all Containers | 6803 | robot_other_clear_all_containers_goods_req | Unbind Goods from all Containers |  |
| Get Audio File List | 6033 | robot_other_audio_list_req | Get Audio File List |  |
| Replay | 6910 | robot_other_replay_req | Replay |  |

## Robot Push API

| API | Number | Message Name | Description | Label |
|---|---|---|---|---|
| Robot Push | 19301 | robot_push | Robot Push |  |
| Set the Robot Push Port | 9300 | robot_push_config_req | Set the Robot Push Port |  |
