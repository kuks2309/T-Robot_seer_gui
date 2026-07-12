# API Error Code

> Source: https://seer-group.feishu.cn/wiki/MZF1wtpYDidjFJkBfykcHUr3n4d (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Appendix

API Error codes, represented by the "ret_code" field in the JSON object of the response data, are used to indicate unsuccessful request execution or errors. If the ret_code is 0 or absent, it means there is no error. If it is not 0, it indicates an error. The error codes are listed in the table below.

> The error code will only appear in the JSON data of the response section.

| ErrorCode | Name | Description |
|---|---|---|
| 40000 | req_unavailable | Request unavailable |
| 40001 | param_missing | Required request parameter missing |
| 40002 | param_type_error | Request parameter type error |
| 40003 | param_illegal | Illegal request parameter |
| 40004 | mode_error | Mode error |
| 40005 | illegal_map_name | Illegal map name |
| 40006 | programming_dsp | Programming firmware |
| 40007 | program_dsp_error | Firmware programming error |
| 40008 | illegal_filename | Illegal filename |
| 40010 | shutdown_error | Shutdown command error |
| 40011 | reboot_error | Reboot command error |
| 40012 | dispatching | Dispatching system control |
| 40013 | robod_error | Robod error |
| 40014 | robod_warning | Robod warning |
| 40015 | manual_charging | Manual charging in progress, cannot move |
| 40016 | emc_status | EMC status activated |
| 40020 | locked | Control seized by another entity |
| 40050 | map_parse_error_ | Map parsing error |
| 40051 | map_not_exists | Map does not exist |
| 40052 | load_map_error | Load map error |
| 40053 | load_mapobj_error | Reload map error |
| 40054 | empty_map | Empty map |
| 40055 | file_not_exists | File does not exist |
| 40056 | map_convert_error | Map conversion failed |
| 40057 | rawmap_not_exists | No available rawmap file |
| 40058 | calib_file_not_exists | No available calibration file |
| 40060 | audio_not_exists | Audio file does not exist |
| 40061 | audio_play_error | Error playing audio |
| 40062 | upload_audio_error | Failed to upload audio file |
| 40063 | audio_is_playing | Audio is currently playing |
| 40069 | model_save_error | Error saving model file |
| 40070 | model_parse_error | Model file parsing error |
| 40071 | calibration_parse_error | Calibration data parsing error |
| 40072 | calibration_save_error | Error saving calibration file |
| 40073 | calibration_clear_error | Error clearing calibration data |
| 40100 | req_timeout | Request execution timeout |
| 40101 | req_forbidden | Request forbidden |
| 40102 | robot_busy | Robot is busy |
| 40199 | robot_internal_error | Internal error |
| 40200 | tasklist_parse_error | Tasklist parsing error |
| 40201 | illegal_tasklist_name | Illegal tasklist name |
| 40202 | tasklist_not_exists | Tasklist does not exist |
| 40203 | tasklist_executing | Tasklist is currently executing |
| 40300 | set_param_type_error | Set parameter type error |
| 40301 | set_param_not_exists | Set parameter does not exist |
| 40302 | set_param_error | Error setting parameter |
| 40310 | save_param_type_error | Save parameter type error |
| 40311 | save_param_not_exists | Save parameter does not exist |
| 40312 | save_param_error | Error saving parameter |
| 40320 | reload_param_type_error | Reload parameter type error |
| 40321 | reload_param_not_exists | Reload parameter does not exist |
| 40322 | reload_param_error | Error reloading parameter |
| 40400 | src_require_error | Failed to obtain control |
| 40401 | src_release_error | Failed to release control |
| 41000 | init_status_error | Initialization status error |
| 41001 | loadmap_status_error | Map load status error. Usually caused by failure to obtain odometry or laser data, or failure to update odometry or laser data. |
| 41002 | reloc_status_error | Relocation status error |
| 41003 | reloc_no_robot_home | RobotHome for relocation not found |
| 41004 | confidence_too_low | Confidence level too low |
| 41100 | no_start_pos | Start position not found |
| 41101 | no_ready_pos | Ready position not found |
| 41102 | no_end_pod | End pod not found |
| 41103 | no_charge_pos | Charging position does not exist |
| 41200 | speed_illegal | Invalid speed value |
| 42000 | roller_connect_error | Roller or belt connection error |
| 42001 | roller_type_unknown | Unknown roller or belt type |
| 42002 | roller_cmd_unsupported | Roller or belt does not support this command |
| 42003 | jack_connect_error | Jack connection error |
| 42004 | jack_type_unknown | Unknown jack type |
| 42005 | jack_cmd_unsupported | Jack does not support this command |
| 43000 | lift_failed | Lift operation failed |
| 44000 | redis_conn_error | Redis connection error |
| 44001 | subchannel_error | Redis subscription error |
| 60000 | robot_error_wtype_res | Incorrect message type. If the user sends a message of a certain type to the wrong port, this response will be received. |
| 60001 | robot_error_utype_res | Unknown message type. The message type number is not defined in the previous context. |
| 60002 | robot_error_data_res | Incorrect data area. This response is received when the data area cannot be deserialized into a JSON object. |
| 60003 | robot_error_version_res | Protocol version error response |
| 60004 | robot_error_hugedata_res | Data area too large. The server will disconnect actively, limiting it to 200 MB. |
