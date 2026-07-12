# SEER Robokit API Protocol — Reference Documentation

English documentation extracted from the SEER Group (仙工智能) Robokit API Protocol public Feishu wiki.

- **Source wiki**: https://seer-group.feishu.cn/wiki/BAKswyH5biNRHgk2piNcULZWnZd (accessed 2026-07-10)
- **Coverage** (241 pages — the full wiki): `ModbusTcp API` (5), `TCP/IP API` intro pages (8: Overview section, API Usage Tutorial, API Overview index), `Robot Status API` (85), `Robot Control API` (9), `Robot Navigation API` (16), `Robot Configuration API` (48), `Other API` (57), `Robot Push API` (2), `Appendix` (4), and top-level `Best Practices` (7)
- Each document contains: request/response API numbers (decimal + hex), message names, description, JSON data-area field tables, and request/response examples, with its source page URL and access date.

## Protocol note

All APIs below follow the Robokit TCP/IP request/response pattern: a request is identified by an API number `N` (e.g. 1000) and answered with API number `N + 10000` (e.g. 11000). Request examples show the 16-byte binary frame (starting with `5A 01`), and the JSON data area (when present) is appended to the frame.

## ModbusTcp API

Modbus register maps for controlling/monitoring the robot over ModbusTCP.

| # | Document | Doc |
|---|----------|-----|
| 001 | Overview (ModbusTcp) | [doc](modbustcp-api/001-overview.md) |
| 002 | Writable register [4x] | [doc](modbustcp-api/002-writable-register-4x.md) |
| 003 | Read-only register [3x] | [doc](modbustcp-api/003-read-only-register-3x.md) |
| 004 | Read-only Status Variable [1x] | [doc](modbustcp-api/004-read-only-status-variable-1x.md) |
| 005 | Writable Status Variable [0x] | [doc](modbustcp-api/005-writable-status-variable-0x.md) |

## TCP/IP API introduction

Protocol fundamentals — read [006 API Message Structure](tcpip-api-intro/006-api-message-structure.md) first when implementing a client.

| # | Document | Doc |
|---|----------|-----|
| 001 | Overview — section container (no body) | [doc](tcpip-api-intro/001-overview.md) |
| 002 | API Usage Tutorial (continuous path-navigation flow) | [doc](tcpip-api-intro/002-api-usage-tutorial.md) |
| 003 | API Overview — official index of all 193 API records (from a Feishu Bitable) | [doc](tcpip-api-intro/003-api-overview.md) |
| 004 | Matters Need Attention | [doc](tcpip-api-intro/004-matters-need-attention.md) |
| 005 | API Introduction | [doc](tcpip-api-intro/005-api-introduction.md) |
| 006 | API Message Structure (binary frame layout) | [doc](tcpip-api-intro/006-api-message-structure.md) |
| 007 | Coordinate System | [doc](tcpip-api-intro/007-coordinate-system.md) |
| 008 | TCP Client Mode | [doc](tcpip-api-intro/008-tcp-client-mode.md) |

## Robot Status API index

| # | API | Request No. | Request Name | Response No. | Doc |
|---|-----|-------------|--------------|--------------|-----|
| 001 | Query the storage bin information seen by the robot | 1803 (0x070B) | robot_status_bins_req | 11803 | [doc](robot-status-api/001-query-the-storage-bin-information-seen-by-the-robot.md) |
| 002 | Query Robot Information | 1000 (0x03E8) | robot_status_info_req | 11000 (0x2AF8) | [doc](robot-status-api/002-query-robot-information.md) |
| 003 | Query robot operation information | 1002 (0x03EA) | robot_status_run_req | 11002 (0x2AFA) | [doc](robot-status-api/003-query-robot-operation-information.md) |
| 004 | Query robot location | 1004 (0x03EC) | robot_status_loc_req | 11004 (0x2AFC) | [doc](robot-status-api/004-query-robot-location.md) |
| 005 | Query robot speed | 1005 (0x03ED) | robot_status_speed_req | 11005 (0x2AFD) | [doc](robot-status-api/005-query-robot-speed.md) |
| 006 | Query the blocked status of the robot | 1006 (0x03EE) | robot_status_block_req | 11006 (0x2AFE) | [doc](robot-status-api/006-query-the-blocked-status-of-the-robot.md) |
| 007 | Query Robot Encoder Status | 1018 (0x03FA) | robot_status_encoder_req | 11018 (0x2B0A) | [doc](robot-status-api/007-query-robot-encoder-status.md) |
| 008 | Query Robot Battery Status | 1007 (0x03EF) | robot_status_battery_req | 11007 (0x2AFF) | [doc](robot-status-api/008-query-robot-battery-status.md) |
| 009 | Query Modbus Data | 1071 (0x042F) | ROBOT_STATUS_MODBUS_REQ | 11071 (0x2B3F) | [doc](robot-status-api/009-query-modbus-data.md) |
| 010 | Query Robot Motor Status | 1040 (0x0410) | robot_status_motor_req | 11040 (0x2B20) | [doc](robot-status-api/010-query-robot-motor-status.md) |
| 011 | Query Robot Laser Point Cloud Data | 1009 (0x03F1) | robot_status_laser_req | 11009 (0x2B01) | [doc](robot-status-api/011-query-robot-laser-point-cloud-data.md) |
| 012 | Query Scanning Status of Robot | 1025 (0x0401) | robot_status_slam_req | 11025 (0x2B11) | [doc](robot-status-api/012-query-scanning-status-of-robot.md) |
| 013 | Query Robot Area Status | 1011 (0x03F3) | robot_status_area_req | 11011 (0x2B03) | [doc](robot-status-api/013-query-robot-area-status.md) |
| 014 | Query Robot Estop Status | 1012 (0x03F4) | robot_status_emergency_req | 11012 (0x2B04) | [doc](robot-status-api/014-query-robot-estop-status.md) |
| 015 | Query Robot I/O Status | 1013 (0x03F5) | robot_status_io_req | 11013 (0x2B05) | [doc](robot-status-api/015-query-robot-i-o-status.md) |
| 016 | Query Robot IMU Data | 1014 (0x03F6) | robot_status_imu_req | 11014 (0x2B06) | [doc](robot-status-api/016-query-robot-imu-data.md) |
| 017 | Query Robot RFID Data | 1015 (0x03F7) | robot_status_rfid_req | 11015 (0x2B07) | [doc](robot-status-api/017-query-robot-rfid-data.md) |
| 018 | Query Robot Ultrasonic Status | 1016 (0x03F8) | robot_status_ultrasonic_req | 11016 (0x2B08) | [doc](robot-status-api/018-query-robot-ultrasonic-status.md) |
| 019 | Query Robot PGV Data | 1017 (0x03F9) | robot_status_pgv_req | 11017 (0x2B09) | [doc](robot-status-api/019-query-robot-pgv-data.md) |
| 020 | Query the navigation status of the robot | 1020 (0x03FC) | robot_status_task_req | 11020 (0x2B0C) | [doc](robot-status-api/020-query-the-navigation-status-of-the-robot.md) |
| 021 | Query the status of the robot task | 1110 (0x456) | robot_status_task_status_package_req | 11110 (0x2B66) | [doc](robot-status-api/021-query-the-status-of-the-robot-task.md) |
| 022 | Query Robot Localization Status | 1021 (0x03FD) | robot_status_reloc_req | 11021 (0x2B0D) | [doc](robot-status-api/022-query-robot-localization-status.md) |
| 023 | Query Robot Map Loading Status | 1022 (0x03FE) | robot_status_loadmap_req | 11022 (0x2B0E) | [doc](robot-status-api/023-query-robot-map-loading-status.md) |
| 024 | Query the status of the jacking mechanism | 1027 (0x0403) | robot_status_jack_req | 11027 (0x2B13) | [doc](robot-status-api/024-query-the-status-of-the-jacking-mechanism.md) |
| 025 | Query the status of the fork (forklift) | 1028 (0x0404) | robot_status_fork_req | 11028 (0x2B14) | [doc](robot-status-api/025-query-the-status-of-the-fork-forklift.md) |
| 026 | Query Robot Roller Status | 1029 (0x0405) | robot_status_roller_req | 11029 (0x2B15) | [doc](robot-status-api/026-query-robot-roller-status.md) |
| 027 | Query Robot Alarm Status | 1050 (0x041A) | robot_status_alarm_req | 11050 (0x2B2A) | [doc](robot-status-api/027-query-robot-alarm-status.md) |
| 028 | Query Batch Data 1 | 1100 (0x044C) | robot_status_all1_req | 11100 (0x2B5C) | [doc](robot-status-api/028-query-batch-data-1.md) |
| 029 | Query Batch Data 2 | 1101 (0x044D) | robot_status_all2_req | 11101 (0x2B5D) | [doc](robot-status-api/029-query-batch-data-2.md) |
| 030 | Query Batch Data 3 | 1102 (0x044E) | robot_status_all3_req | 11102 (0x2B5E) | [doc](robot-status-api/030-query-batch-data-3.md) |
| 031 | Query Robot Current Control Owner | 1060 (0x0424) | robot_status_current_lock_req | 11060 (0x2B34) | [doc](robot-status-api/031-query-robot-current-control-owner.md) |
| 032 | Query Loaded Map and Stored Map | 1300 (0x0514) | robot_status_map_req | 11300 (0x2C24) | [doc](robot-status-api/032-query-loaded-map-and-stored-map.md) |
| 033 | Query Station Information of Currently Loaded Map | 1301 (0x0515) | robot_status_station_res * | 11301 (0x2C25) | [doc](robot-status-api/033-query-station-information-of-currently-loaded-map.md) |
| 034 | Query MD5 Value of Specified Map List | 1302 (0x0516) | obot_status_mapmd5_req * | 11302 (0x2C26) | [doc](robot-status-api/034-query-md5-value-of-specified-map-list.md) |
| 035 | Query the Path between Any Two Points | 1303 (0x0517) | robot_status_get_path_req | 11303 (0x2C27) | [doc](robot-status-api/035-query-the-path-between-any-two-points.md) |
| 036 | Query Robot Support Calibration List | 1509 | ROBOT_STATUS_CALIB_SUPPORT_LIST_REQ | 11509 | [doc](robot-status-api/036-query-robot-support-calibration-list.md) |
| 037 | Query Robot Calibration Status | 1510 | ROBOT_STATUS_CALIB_STATUS_REQ | 11510 | [doc](robot-status-api/037-query-robot-calibration-status.md) |
| 038 | Query Robot Calibration File | 1511 | ROBOT_STATUS_CALIB_DATA_REQ | 11511 | [doc](robot-status-api/038-query-robot-calibration-file.md) |
| 039 | Query Robot Parameters | 1400 (0x0578) | robot_status_params_req | 11400 (0x2C88) | [doc](robot-status-api/039-query-robot-parameters.md) |
| 040 | Download the Robot Model File | 1500 (0x05DC) | robot_status_model_req | 11500 (0x2CEC) | [doc](robot-status-api/040-download-the-robot-model-file.md) |
| 041 | Query camera calibration images | 1668 (0x0684) | robot_status_cameradata_req | 11668 (0x2D94) | [doc](robot-status-api/041-query-camera-calibration-images.md) |
| 042 | Upload robot file | 1799 (0x0707) | robot_status_uploadfile_req | 11799 (0x2E17) | [doc](robot-status-api/042-upload-robot-file.md) |
| 043 | Download robot file | 1800 (0x0708) | robot_status_downloadfile_req | 11800 (0x2E18) | [doc](robot-status-api/043-download-robot-file.md) |
| 044 | Query the robot file list | 1798 (0x0706) | robot_status_listfile_req | 11798 (0x2E16) | [doc](robot-status-api/044-query-the-robot-file-list.md) |
| 045 | Query the robot script list | 1506 (0x05E2) | robot_status_script_info_req | 11506 (0x2CF2) | [doc](robot-status-api/045-query-the-robot-script-list.md) |
| 046 | Query the detailed list of robot scripts | 1507 (0x05E3) | robot_status_script_detailslist_req | 11507 (0x2CF3) | [doc](robot-status-api/046-query-the-detailed-list-of-robot-scripts.md) |
| 047 | Query Default Parameters of Robot Script | 1508 (0x05E4) | robot_status_script_args_req | 11508 (0x2CF4) | [doc](robot-status-api/047-query-default-parameters-of-robot-script.md) |
| 048 | Query Transparent Data | 1900 | robot_status_transparent_data_req | 11900 | [doc](robot-status-api/048-query-transparent-data.md) |
| 049 | Calculate Coordinate Transformation of Robotic Arms | 1670 (0x0686) | robot_status_armcalculate_req | 11670 (0x2D96) | [doc](robot-status-api/049-calculate-coordinate-transformation-of-robotic-arms.md) |
| 050 | Query Status of Robotic Arm | 1669 (0x0685) | robot_status_armstatus_req | 11669 (0x2D95) | [doc](robot-status-api/050-query-status-of-robotic-arm.md) |
| 051 | Robotic Arm Motion Control | 1673 (0x0689) | robot_status_armmove_req | 11673 (0x2D99) | [doc](robot-status-api/051-robotic-arm-motion-control.md) |
| 052 | Robot Arm binTask | 1671 (0x0687) | robot_status_armtask_req | 11671 (0x2D97) | [doc](robot-status-api/052-robot-arm-bintask.md) |
| 053 | Robotic Arm Teaching Panel Control | 1674 (0x068A) | robot_status_armoperation_req | 11674 (0x2D9A) | [doc](robot-status-api/053-robotic-arm-teaching-panel-control.md) |
| 054 | Query the Point Cloud Image of the Currently Recognized Camera | 1675 (0x068B) | robot_status_cloudprojection_req | 11675 | [doc](robot-status-api/054-query-the-point-cloud-image-of-the-currently-recognized-camera.md) |
| 055 | Run Start Battery Script | 1901 (0x076D) | robot_status_startbatteryscript_req | 11901 (0x2E7D) | [doc](robot-status-api/055-run-start-battery-script.md) |
| 056 | Stop Robot Battery Script | 1902 (0x076E) | robot_status_stopbatteryscript_req | 11902 (0x2E7E) | [doc](robot-status-api/056-stop-robot-battery-script.md) |
| 057 | Start Ambient Lamp Script | 1903 (0x076F) | robot_status_startdmxscript_req | 11903 (0x2E7F) | [doc](robot-status-api/057-start-ambient-lamp-script.md) |
| 058 | Stop Ambient Lamp Script | 1904 (0x0770) | robot_status_stopdmxscript_req | 11904 (0x2E80) | [doc](robot-status-api/058-stop-ambient-lamp-script.md) |
| 059 | Query the 3D QR code during mapping | 1665 (0x0681) | robot_status_3dtag_req | 11665 (0x2D91) | [doc](robot-status-api/059-query-the-3d-qr-code-during-mapping.md) |
| 060 | Emulation from File Recognition | 1676 (0x068C) | robot_status_recofiles_req | 11675 (0x2D9C) * | [doc](robot-status-api/060-emulation-from-file-recognition.md) |
| 061 | Query Driver Params | 1750 (0x06D6) | robot_status_canframe_req | 11750 (0x2DE6) | [doc](robot-status-api/061-query-driver-params.md) |
| 062 | Query GNSS Connection Status | 1760 (0x06E0) | robot_status_gnsscheck_req | 11760 (0x2DF0) | [doc](robot-status-api/062-query-gnss-connection-status.md) |
| 063 | Query List of GNSS Devices | 1761 (0x06E1) | robot_status_gnss_list_req | 11761 (0x2DF1) | [doc](robot-status-api/063-query-list-of-gnss-devices.md) |
| 064 | Query Robot Sound Status | 1850 (0x073A) | robot_status_sound_req | 11850 (0x2E4A) | [doc](robot-status-api/064-query-robot-sound-status.md) |
| 065 | Download Handle Custom Binding Event | 1852 (0x073C) | robot_status_joystick_keymap_req | 11852 (0x2E4C) | [doc](robot-status-api/065-download-handle-custom-binding-event.md) |
| 066 | Query the Cost Map | 1513 (0x05E9) | robot_status_costmap_req | 11513 (0x2CF9) | [doc](robot-status-api/066-query-the-cost-map.md) |
| 067 | Camera intrinsic calibration | 1906 (0x0772) | robot_status_get_param_for_calib | 11906 | [doc](robot-status-api/067-camera-intrinsic-calibration.md) |
| 068 | Get parameter list information (unpublished) | 1910 (0x0776) | robot_status_param_file_list_req | 11910 | [doc](robot-status-api/068-get-parameter-list-information-unpublished.md) |
| 069 | Get map list information (unpublished) | 1911 (0x0777) | robot_status_map_list_req | 11911 | [doc](robot-status-api/069-get-map-list-information-unpublished.md) |
| 070 | Download Map Project (Unpublished) | 1912 (0x0778) | robot_status_download_map_req | 11912 | [doc](robot-status-api/070-download-map-project-unpublished.md) |
| 071 | Download Application Parameter File (3.5) | 1913 (0x0779) | robot_status_download_app_param_req | 11913 | [doc](robot-status-api/071-download-application-parameter-file-3-5.md) |
| 072 | Get Script File List (3.5) | 1921 (0x0781) | robot_status_scripts_list_req | 11921 | [doc](robot-status-api/072-get-script-file-list-3-5.md) |
| 073 | Notification System File Modification (3.5) | 1920 (0x0780) | robot_status_sys_param_change_notice_req | 11920 | [doc](robot-status-api/073-notification-system-file-modification-3-5.md) |
| 074 | Download Device Parameter File (3.5) | 1914 (0x077A) | robot_status_download_device_param_req | 11914 | [doc](robot-status-api/074-download-device-parameter-file-3-5.md) |
| 075 | Get a List of Device Parameter Files (3.5) | 1915 (0x077B) | robot_status_download_device_param_req * | 11914 (0x2E8A) * | [doc](robot-status-api/075-get-a-list-of-device-parameter-files-3-5.md) |
| 076 | Query the Storage Bin Information Bound to the Site | 1310 | robot_status_station_bin_locations_req | 11310 | [doc](robot-status-api/076-query-the-storage-bin-information-bound-to-the-site.md) |
| 077 | Query TCP Client Information | 1001 | robot_status_client_req | 11001 | [doc](robot-status-api/077-query-tcp-client-information.md) |
| 078 | Query the brake status of the controller | 1008 | robot_status_brake_req | 11008 | [doc](robot-status-api/078-query-the-brake-status-of-the-controller.md) |
| 079 | Query obstacle information | 1019 | robot_status_obstacle_req | 11019 | [doc](robot-status-api/079-query-obstacle-information.md) |
| 080 | Query calibration status | 1023 (0x03FF) | robot_status_calibration_req | 11023 (0x2B0F) | [doc](robot-status-api/080-query-calibration-status.md) |
| 081 | Query following status | 1024 | robot_status_follow_req | 11024 | [doc](robot-status-api/081-query-following-status.md) |
| 082 | Query the robot task list | 1026 | robot_status_tasklist_req | 11026 | [doc](robot-status-api/082-query-the-robot-task-list.md) |
| 083 | Query Fork Status | 1031 | robot_status_hook_req | 11031 | [doc](robot-status-api/083-query-fork-status.md) |
| 084 | Query historical control right information | 1061 | robot_status_lock_history_req | 11061 | [doc](robot-status-api/084-query-historical-control-right-information.md) |
| 085 | Query sensor information | 1105 | robot_status_sensors_data_req | 11105 | [doc](robot-status-api/085-query-sensor-information.md) |

`*` — the value is shown verbatim from the wiki, which contains an apparent typo or inconsistency at this spot (e.g. `obot_status_mapmd5_req` missing its leading `r`, a `_res` name listed for a request, a response number that does not match its own hex, or names/numbers duplicated from a neighboring page). Not corrected here — verify against the live wiki or the device before relying on these specific entries.

## Robot Control API index

| # | API | Request No. | Request Name | Response No. | Doc |
|---|-----|-------------|--------------|--------------|-----|
| 001 | Stop open-loop motion | 2000 | robot_control_stop_req | 12000 | [doc](robot-control-api/001-stop-open-loop-motion.md) |
| 002 | Confirm Correct Location | 2003 | robot_control_comfirmloc_req | 12003 | [doc](robot-control-api/002-confirm-correct-location.md) |
| 003 | Relocation | 2002 | robot_control_reloc_req | 12002 | [doc](robot-control-api/003-relocation.md) |
| 004 | Cancel Relocation | 2004 | robot_control_cancelreloc_req | 12004 | [doc](robot-control-api/004-cancel-relocation.md) |
| 005 | Open Loop Motion | 2010 | robot_control_motion_req | 12010 | [doc](robot-control-api/005-open-loop-motion.md) |
| 006 | Switch the loaded map | 2022 | robot_control_loadmap_req | 12022 | [doc](robot-control-api/006-switch-the-loaded-map.md) |
| 007 | Clear Motor Encoder | 2024 | robot_control_clearmotorencoder_req | 12024 | [doc](robot-control-api/007-clear-motor-encoder.md) |
| 008 | Clear Weight Sensor Value | 2026 | robot_control_clear_weightdevvalue_req | 12024 (0x2EFA) * | [doc](robot-control-api/008-clear-weight-sensor-value.md) |
| 009 | Upload and switch to load the map | 2025 | robot_control_upload_and_loadmap_req | 12025 | [doc](robot-control-api/009-upload-and-switch-to-load-the-map.md) |

## Robot Navigation API index

| # | API | Request No. | Request Name | Response No. | Doc |
|---|-----|-------------|--------------|--------------|-----|
| 001 | Path Navigation | 3051 (0x0BEB) | robot_task_gotarget_req | 13051 (0x32FB) | [doc](robot-navigation-api/001-path-navigation.md) |
| 002 | Designated Path Navigation | 3066 (0x0BFA) | robot_task_gotargetlist_req | 13066 (0x330A) | [doc](robot-navigation-api/002-designated-path-navigation.md) |
| 003 | Translation | 3055 (0x0BEF) | robot_task_translate_req | 13055 (0x32FF) | [doc](robot-navigation-api/003-translation.md) |
| 004 | Rotation | 3056 (0x0BF0) | robot_task_turn_req | 13056 (0x3300) | [doc](robot-navigation-api/004-rotation.md) |
| 005 | Circular Motion | 3058 (0x0BF2) | robot_task_circular_req | 13058 (0x3302) | [doc](robot-navigation-api/005-circular-motion.md) |
| 006 | Enable and Disable Paths | 3059 (0x0BF3) | robot_task_path_req | 13059 (0x3303) | [doc](robot-navigation-api/006-enable-and-disable-paths.md) |
| 007 | Tray Rotation | 3057 (0x0BF1) | robot_task_spin_req | 13057 (0x3301) | [doc](robot-navigation-api/007-tray-rotation.md) |
| 008 | Pause Navigation | 3001 (0x0BB9) | robot_task_pause_req | 13001 (0x32C9) | [doc](robot-navigation-api/008-pause-navigation.md) |
| 009 | Resume Navigation | 3002 (0x0BBA) | robot_task_resume_req | 13002 (0x32CA) | [doc](robot-navigation-api/009-resume-navigation.md) |
| 010 | Cancel Navigation | 3003 (0x0BBB) | robot_task_cancel_req | 13003 (0x32CB) | [doc](robot-navigation-api/010-cancel-navigation.md) |
| 011 | Query the Robot Task Chain | 3101 (0x0C1D) | robot_tasklist_status_req | 13101 (0x332D) | [doc](robot-navigation-api/011-query-the-robot-task-chain.md) |
| 012 | Query the Robot Task Chain List | 3115 (0x0C2B) | robot_tasklist_list_req | 13115 (0x333B) | [doc](robot-navigation-api/012-query-the-robot-task-chain-list.md) |
| 013 | Execute Pre-Stored Tasks | 3106 (0x0C22) | robot_tasklist_name_req | 13106 (0x3332) | [doc](robot-navigation-api/013-execute-pre-stored-tasks.md) |
| 014 | Get Navigation Path | 3053 (0x0BED) | robot_task_target_path_req | 13053 (0x32FD) | [doc](robot-navigation-api/014-get-navigation-path.md) |
| 015 | Clear the specified navigation path | 3067 (0x0BFB) | robot_task_cleartargetlist_req | 13067 (0x330B) | [doc](robot-navigation-api/015-clear-the-specified-navigation-path.md) |
| 016 | Clear the specified navigation path based on the task ID | 3068 (0x0BFC) | robot_task_safeclearmovements_req | 13068 (0x330C) | [doc](robot-navigation-api/016-clear-the-specified-navigation-path-based-on-the-task-id.md) |

## Robot Configuration API index

| # | API | Request No. | Request Name | Response No. | Doc |
|---|-----|-------------|--------------|--------------|-----|
| 001 | Load Map to Robot | 4010 (0x0FAA) | robot_config_uploadmap_req | 14010 (0x36BA) | [doc](robot-configuration-api/001-load-map-to-robot.md) |
| 002 | Preempt Control | 4005 (0x0FA5) | robot_config_lock_req | 14005 (0x36B5) | [doc](robot-configuration-api/002-preempt-control.md) |
| 003 | Release Control | 4006 (0x0FA6) | robot_config_unlock_req | 14006 (0x36B6) | [doc](robot-configuration-api/003-release-control.md) |
| 004 | Configure Ultrasonic | 4130 (0x1022) | robot_config_ultrasonic_req | 14130 (0x3732) | [doc](robot-configuration-api/004-configure-ultrasonic.md) |
| 005 | Clear Goods Shape | 4356 (0x1104) | robot_config_clear_goodsshape_req | 14356 (0x3814) | [doc](robot-configuration-api/005-clear-goods-shape.md) |
| 006 | Set Shelf Description File | 4357 (0x1105) | robot_config_set_shelfshape_req | 14357 (0x3815) | [doc](robot-configuration-api/006-set-shelf-description-file.md) |
| 007 | Set GNSS to Rover mode | 4462 (0x116E) | robot_config_set_gnss_rover_req | 14462 (0x387E) | [doc](robot-configuration-api/007-set-gnss-to-rover-mode.md) |
| 008 | Set GNSS Baudrate | 4461 (0x116D) | robot_config_set_gnss_baudrate_req | 14461 (0x387D) | [doc](robot-configuration-api/008-set-gnss-baudrate.md) |
| 009 | Set Driver Params | 4400 (0x1130) | robot_config_send_canframe_req | 14400 (0x3840) | [doc](robot-configuration-api/009-set-driver-params.md) |
| 010 | Reset GNSS Configuration | 4460 (0x116C) | robot_config_reset_gnss_req | 14460 (0x387C) | [doc](robot-configuration-api/010-reset-gnss-configuration.md) |
| 011 | Remove Dynamic Obstacles | 4352 (0x1100) | robot_config_removeobstacle_req | 14352 (0x3810) | [doc](robot-configuration-api/011-remove-dynamic-obstacles.md) |
| 012 | Delete Map in Robot | 4012 (0x0FAC) | robot_config_removemap_req | 14012 (0x36BC) | [doc](robot-configuration-api/012-delete-map-in-robot.md) |
| 013 | Set Robot Params Temporarily | 4100 (0x1004) | robot_config_setparams_req | 14100 (0x3714) | [doc](robot-configuration-api/013-set-robot-params-temporarily.md) |
| 014 | Set Robot Params Permanently | 4101 (0x1005) | robot_config_saveparams_req | 14101 (0x3715) | [doc](robot-configuration-api/014-set-robot-params-permanently.md) |
| 015 | Restore Robot Params | 4102 (0x1006) | robot_config_reloadparams_req | 14102 (0x3716) | [doc](robot-configuration-api/015-restore-robot-params.md) |
| 016 | Configure Robot Push Port | 4091 (0x0FFB) | robot_config_push_req | 14091 (0x370B) | [doc](robot-configuration-api/016-configure-robot-push-port.md) |
| 017 | Motor Clear Fault | 4151 | robot_config_motor_clear_fault_req | 14151 | [doc](robot-configuration-api/017-motor-clear-fault.md) |
| 018 | Motor Calibration | 4150 | robot_config_motor_calib_req | 14150 | [doc](robot-configuration-api/018-motor-calibration.md) |
| 019 | Download Maps from Robots | 4011 | robot_config_downloadmap_req | 14011 | [doc](robot-configuration-api/019-download-maps-from-robots.md) |
| 020 | Upload robot script | 4021 | robot_config_uploadscript_req | 14021 | [doc](robot-configuration-api/020-upload-robot-script.md) |
| 021 | Download Robot Script | 4022 | robot_config_downloadscript_req | 14022 | [doc](robot-configuration-api/021-download-robot-script.md) |
| 022 | Upload the Model File to Robot | 4200 | robot_config_model_req | 14200 | [doc](robot-configuration-api/022-upload-the-model-file-to-robot.md) |
| 023 | Delete Robot Script | 4023 | robot_config_removescript_req | 14023 | [doc](robot-configuration-api/023-delete-robot-script.md) |
| 024 | 3D QR Code Mapping | 4353 | robot_config_3dtagmapping_req | 14353 | [doc](robot-configuration-api/024-3d-qr-code-mapping.md) |
| 025 | Configure DI | 4140 | robot_config_DI_req | 14140 | [doc](robot-configuration-api/025-configure-di.md) |
| 026 | Set up Calibration Process Data | 4201 | ROBOT_CONFIG_CALIB_PUSH_DATA_REQ | 14201 | [doc](robot-configuration-api/026-set-up-calibration-process-data.md) |
| 027 | Confirmation of Calibration Data | 4202 | ROBOT_CONFIG_CALIB_CONFIRM_REQ | 14202 | [doc](robot-configuration-api/027-confirmation-of-calibration-data.md) |
| 028 | Clear Calibration Data according to Calibration Type | 4203 | ROBOT_CONFIG_CALIB_CLEAR_REQ | 14203 | [doc](robot-configuration-api/028-clear-calibration-data-according-to-calibration-type.md) |
| 029 | Clear the Robot.cp File | 4209 | ROBOT_CONFIG_CALIB_CLEAR_ALL_REQ | 14209 | [doc](robot-configuration-api/029-clear-the-robot-cp-file.md) |
| 030 | Set Third-Party Warning | 4802 | robot_config_setwarning_req | 14802 | [doc](robot-configuration-api/030-set-third-party-warning.md) |
| 031 | Clear Third-Party Warning | 4803 | robot_config_clearwarning_req | 14803 | [doc](robot-configuration-api/031-clear-third-party-warning.md) |
| 032 | Set Third-Party Error | 4800 | robot_config_seterror_req | 14800 | [doc](robot-configuration-api/032-set-third-party-error.md) |
| 033 | Clear Robot's All Errors | 4009 (0x0FA9) | robot_config_clearallerrors_req | 14009 (0x36B9) | [doc](robot-configuration-api/033-clear-robot-s-all-errors.md) |
| 034 | Reset Running Info | 4450 (0x1162) | robot_config_clear_odo_req | 14450 (0x3872) | [doc](robot-configuration-api/034-reset-running-info.md) |
| 035 | Clear Shelf Description File | 4356 (0x1104) * | robot_config_clear_goodsshape_req * | 14356 (0x3814) * | [doc](robot-configuration-api/035-clear-shelf-description-file.md) |
| 036 | Clear Third-Party Error | 4801 (0x12C1) | robot_config_clearerror_req | 14801 (0x39D1) | [doc](robot-configuration-api/036-clear-third-party-error.md) |
| 037 | Insert Dynamic Obstacles (Robot Coordinate System) | 4350 (0x10FE) | robot_config_addobstacle_req | 14350 (0x380E) | [doc](robot-configuration-api/037-insert-dynamic-obstacles-robot-coordinate-system.md) |
| 038 | Insert dynamic obstacle (world coordinate system) | 4351 (0x10FF) | robot_config_addgobstacle_req | 14351 (0x380F) | [doc](robot-configuration-api/038-insert-dynamic-obstacle-world-coordinate-system.md) |
| 039 | Upload Handle Custom Binding Event | 4470 (0x1176) | robot_config_joystick_bind_keymap_req | 14021 (0x3886) * | [doc](robot-configuration-api/039-upload-handle-custom-binding-event.md) |
| 040 | Set up safety lasers | 4451 (0x1163) | robot_config_set_safe_laser_req | 14451 (0x3873) | [doc](robot-configuration-api/040-set-up-safety-lasers.md) |
| 041 | Delete Application Parameter File (Unreleased) | 4480 (0x1180) | robot_config_remove_app_param_req | 14480 (0x3890) | [doc](robot-configuration-api/041-delete-application-parameter-file-unreleased.md) |
| 042 | Upload Application Parameter File (Unreleased) | 4481 (0x1181) | robot_config_upload_app_param_req | 14481 (0x3891) | [doc](robot-configuration-api/042-upload-application-parameter-file-unreleased.md) |
| 043 | Upload Device Parameter File (Unreleased) | 4482 (0x1182) | robot_config_upload_device_param_req | 14481 (0x3891) * | [doc](robot-configuration-api/043-upload-device-parameter-file-unreleased.md) |
| 044 | Update Map File (Unreleased) | 4485 (0x1185) | robot_config_update_map_req | 14485 (0x3895) | [doc](robot-configuration-api/044-update-map-file-unreleased.md) |
| 045 | Delete Map Files (Unreleased 3.5) | 4486 (0x1186) | robot_config_remove_map_req | 14486 (0x3896) | [doc](robot-configuration-api/045-delete-map-files-unreleased-3-5.md) |
| 046 | Rename Map File (Unreleased 3.5) | 4487 (0x1187) | robot_config_rename_map_req | 14487 (0x3897) | [doc](robot-configuration-api/046-rename-map-file-unreleased-3-5.md) |
| 047 | Upload and Switch Map Files (unreleased 3.5) | 4488 (0x1188) | robot_config_upload_and_switch_map_req | 14488 (0x3898) | [doc](robot-configuration-api/047-upload-and-switch-map-files-unreleased-3-5.md) |
| 048 | Switch map files (unreleased 3.5) | 4489 (0x1189) | robot_config_switch_map_req | 14489 (0x3899) | [doc](robot-configuration-api/048-switch-map-files-unreleased-3-5.md) |

## Other API index

| # | API | Request No. | Request Name | Response No. | Doc |
|---|-----|-------------|--------------|--------------|-----|
| 001 | Download Audio Files | 6031 | robot_other_download_audio_req | 16031 | [doc](other-api/001-download-audio-files.md) |
| 002 | Upload Audio Files | 6030 | robot_other_upload_audio_req | 16030 | [doc](other-api/002-upload-audio-files.md) |
| 003 | Write Modbus data | 6086 | ROBOT_OTHER_SET_MODBUS_REQ | 16086 | [doc](other-api/003-write-modbus-data.md) |
| 004 | Write Peripheral User-defined Data | 6049 | robot_other_write_peripheral_data_req | 16049 | [doc](other-api/004-write-peripheral-user-defined-data.md) |
| 005 | Update transparent data | 6900 | robot_other_update_transparent_data_req | 16900 | [doc](other-api/005-update-transparent-data.md) |
| 006 | Storage Bin Detection | 6901 | robot_other_bin_detect_req | 16901 | [doc](other-api/006-storage-bin-detection.md) |
| 007 | Stop Fork Motion | 6041 | robot_other_stop_fork_req | 16041 | [doc](other-api/007-stop-fork-motion.md) |
| 008 | Stop Playing Audio | 6012 | robot_other_stop_audio_req | 16012 | [doc](other-api/008-stop-playing-audio.md) |
| 009 | Soft Emergency Stop | 6004 | robot_other_softemc_req | 16004 | [doc](other-api/009-soft-emergency-stop.md) |
| 010 | Set Virtual DI | 6020 | robot_other_setvdi_req | 16020 | [doc](other-api/010-set-virtual-di.md) |
| 011 | Set Relay | 6003 | robot_other_setrelay_req | 16003 | [doc](other-api/011-set-relay.md) |
| 012 | Batch set DO | 6002 | robot_other_setdos_req | 16002 | [doc](other-api/012-batch-set-do.md) |
| 013 | Set DO | 6001 | robot_other_setdo_req | 16001 | [doc](other-api/013-set-do.md) |
| 014 | Set Charging Relay | 6005 | robot_other_setchargingrelay_req | 16005 | [doc](other-api/014-set-charging-relay.md) |
| 015 | Motor Enabling and Disabling | 6201 | robot_other_set_motor_enable_req | 16201 | [doc](other-api/015-motor-enabling-and-disabling.md) |
| 016 | Set Fork Height | 6040 | robot_other_set_fork_height_req | 16040 | [doc](other-api/016-set-fork-height.md) |
| 017 | Roller (belt) Stop | 6067 | robot_other_roller_stop_req | 16067 | [doc](other-api/017-roller-belt-stop.md) |
| 018 | Roller (belt) Left Unload | 6062 | robot_other_roller_left_unload_req | 16062 | [doc](other-api/018-roller-belt-left-unload.md) |
| 019 | Roller (belt) Right Unload | 6064 | robot_other_roller_right_unload_req | 16064 | [doc](other-api/019-roller-belt-right-unload.md) |
| 020 | Roller (belt) Right Roll | 6054 | robot_other_roller_right_roll_req | 16054 | [doc](other-api/020-roller-belt-right-roll.md) |
| 021 | Roller (belt) Right Pre-Load | 6066 | robot_other_roller_right_pre_load_req | 16066 | [doc](other-api/021-roller-belt-right-pre-load.md) |
| 022 | Roller (belt) Right Load | 6063 | robot_other_roller_right_load_req | 16063 | [doc](other-api/022-roller-belt-right-load.md) |
| 023 | Roller (belt) Left Roll | 6053 | robot_other_roller_left_roll_req | 16053 | [doc](other-api/023-roller-belt-left-roll.md) |
| 024 | Roller (belt) Inverse Left and Right | 6068 | robot_other_roller_left_right_inverse_req | 16068 | [doc](other-api/024-roller-belt-inverse-left-and-right.md) |
| 025 | Roller (belt) Left Pre-Load | 6065 | robot_other_roller_left_pre_load_req | 16065 | [doc](other-api/025-roller-belt-left-pre-load.md) |
| 026 | Roller (belt) Left Load | 6061 | robot_other_roller_left_load_req | 16061 | [doc](other-api/026-roller-belt-left-load.md) |
| 027 | Roller (belt) Front Unload | 6056 | robot_other_roller_front_unload_req | 16056 | [doc](other-api/027-roller-belt-front-unload.md) |
| 028 | Roller (belt) Front Roll | 6051 | robot_other_roller_front_roll_req | 16051 | [doc](other-api/028-roller-belt-front-roll.md) |
| 029 | Roller (belt) Front Pre-Load | 6057 | robot_other_roller_front_pre_load_req | 16057 | [doc](other-api/029-roller-belt-front-pre-load.md) |
| 030 | Roller (belt) Front Load | 6055 | robot_other_roller_front_load_req | 16055 | [doc](other-api/030-roller-belt-front-load.md) |
| 031 | Roller (belt) Inverse Front and Back | 6069 | robot_other_roller_front_back_inverse_req | 16069 | [doc](other-api/031-roller-belt-inverse-front-and-back.md) |
| 032 | Roller (belt) Back Unload | 6059 | robot_other_roller_back_unload_req | 16059 | [doc](other-api/032-roller-belt-back-unload.md) |
| 033 | Roller (belt) Back Roll | 6052 | robot_other_roller_back_roll_req | 16052 | [doc](other-api/033-roller-belt-back-roll.md) |
| 034 | Roller (belt) Back Pre-Load | 6060 | robot_other_roller_back_pre_load_req | 16060 | [doc](other-api/034-roller-belt-back-pre-load.md) |
| 035 | Roller (belt) Back Load | 6058 | robot_other_roller_back_load_req | 16058 | [doc](other-api/035-roller-belt-back-load.md) |
| 036 | Resume Audio | 6011 | robot_other_resume_audio_req | 16011 | [doc](other-api/036-resume-audio.md) |
| 037 | Clear Cargo Status | 6080 | robot_other_reset_cargo_req | 16080 | [doc](other-api/037-clear-cargo-status.md) |
| 038 | Play Audio | 6000 | robot_other_speaker_req | 16000 | [doc](other-api/038-play-audio.md) |
| 039 | Pause Audio | 6010 | robot_other_pause_audio_req | 16010 | [doc](other-api/039-pause-audio.md) |
| 040 | Lifting Unload | 6071 | robot_other_jack_unload_req | 16071 | [doc](other-api/040-lifting-unload.md) |
| 041 | Lifting Stop | 6072 | robot_other_jack_stop_req | 16072 | [doc](other-api/041-lifting-stop.md) |
| 042 | Lifting Height | 6073 | robot_other_jack_set_height_req | 16073 | [doc](other-api/042-lifting-height.md) |
| 043 | Lifting Load | 6070 | robot_other_jack_load_req | 16070 | [doc](other-api/043-lifting-load.md) |
| 044 | Hook Unload | 6083 | robot_other_hook_unload_req | 16083 | [doc](other-api/044-hook-unload.md) |
| 045 | Hook Load | 6082 | robot_other_hook_load_req | 16082 | [doc](other-api/045-hook-load.md) |
| 046 | Start Calibration | 6110 | ROBOT_OTHER_CALIBRATE_REQ | 16110 | [doc](other-api/046-start-calibration.md) |
| 047 | Cancel Calibration | 6111 | ROBOT_OTHER_ENDCALIBRATE_REQ | 16111 | [doc](other-api/047-cancel-calibration.md) |
| 048 | Get the Current Calibration Result | 6112 | ROBOT_OTHER_CALIB_RESULT_REQ | 16112 | [doc](other-api/048-get-the-current-calibration-result.md) |
| 049 | Calibration Process Visualization | 6115 | robot_other_calib_allinone2_req | 16115 | [doc](other-api/049-calibration-process-visualization.md) |
| 050 | Start map scanning | 6100 | robot_other_slam_req | 16100 | [doc](other-api/050-start-map-scanning.md) |
| 051 | End SLAM | 6101 | robot_other_endslam_req | 16101 | [doc](other-api/051-end-slam.md) |
| 052 | Bind Goods to Containers | 6804 | robot_other_set_container_goods_req | 16804 | [doc](other-api/052-bind-goods-to-containers.md) |
| 053 | Unbind the specified goods | 6801 | robot_other_clear_goods_req | 16801 | [doc](other-api/053-unbind-the-specified-goods.md) |
| 054 | Unbind Goods from Designated Containers | 6802 | robot_other_clear_container_req | 6802 * | [doc](other-api/054-unbind-goods-from-designated-containers.md) |
| 055 | Unbind Goods from all Containers | 6803 | robot_other_clear_all_containers_goods_req | 6803 * | [doc](other-api/055-unbind-goods-from-all-containers.md) |
| 056 | Get Audio File List | 6033 | robot_other_audio_list_req | 16033 | [doc](other-api/056-get-audio-file-list.md) |
| 057 | Replay | 6910 (0x1AFE) | robot_other_replay_req | 16910 | [doc](other-api/057-replay.md) |

## Robot Push API index

| # | API | Request No. | Request Name | Response No. | Doc |
|---|-----|-------------|--------------|--------------|-----|
| 001 | Robot Push | — (push message, no request) | robot_push | 19301 | [doc](robot-push-api/001-robot-push.md) |
| 002 | Set the Robot Push Port | 9300 | robot_push_config_req | 19300 | [doc](robot-push-api/002-set-the-robot-push-port.md) |

## Appendix

| # | Document | Doc |
|---|----------|-----|
| 001 | Model File Format | [doc](appendix/001-model-file-format.md) |
| 002 | Alarm Code (full alarm-code listing: Fatal / Error / Warning) | [doc](appendix/002-alarm-code.md) |
| 003 | API Error Code | [doc](appendix/003-api-error-code.md) |
| 004 | 3D Map Format | [doc](appendix/004-3d-map-format.md) |

## Best Practices

| # | Document | Doc |
|---|----------|-----|
| 001 | Implement Scheduling | [doc](best-practices/001-implement-scheduling.md) |
| 002 | Implement TCP-Client(Python) | [doc](best-practices/002-implement-tcp-client-python.md) |
| 003 | Implement TCP-Client(C++) — GitHub link page | [doc](best-practices/003-implement-tcp-client-c.md) |
| 004 | Implement TCP-Client(C#) — GitHub link page | [doc](best-practices/004-implement-tcp-client-c.md) |
| 005 | Implement TCP-Client(C#) — duplicate page in wiki, same GitHub link | [doc](best-practices/005-implement-tcp-client-c.md) |
| 006 | Get Scan Data — section container (no body) | [doc](best-practices/006-get-scan-data.md) |
| 007 | Real-time Get 3D Scanning Data | [doc](best-practices/007-real-time-get-3d-scanning-data.md) |

## Extraction method

Pages were opened one by one in Chrome (Feishu public wiki, guest access) via GUI automation; the full text of each page was copied from the rendered document and converted to markdown. Tables were reconstructed from the copied cell sequences. A few pages embed elements that Feishu does not export as text; these spots are marked with a note inside the affected doc.
