# Real-time Get 3D Scanning Data

> Source: https://seer-group.feishu.cn/wiki/GSorwxWbYisjiTkBMxDcGnj2nBh (accessed 2026-07-10)
> Robokit API Protocol > Best Practices

## Start 3D scanning

Send the following data to the 6100 instruction through port 19210.

Request data:

```json
{
        "slam_type":4,
        "real_time":false
}
```

Through the 1100 command on port 19204, the status of the slam_status can be queried as 4, indicating that 3D real-time scanning is in progress.

## Get 3D scan data via API

Obtain a list of rawmap compressed files (.zip) through the 1780 instruction on port 19204.

Request data (0 means starting from the 0th file):

```json
{
        "index":0
}
```

Return data (robotkit_yyyy_MM_dd_hh-mm-ss is the timestamp; 0 represents the index of the file):

```json
{
  "list": [
    "robokit_2022-12-01_14-59-24.0.zip",
    "robokit_2022-12-01_14-59-24.1.zip", 
    "robokit_2022-12-01_14-59-24.2.zip"]
}
```

Download the specified file through port 19204:

```json
{
  "type":"users",
  "file_path":"robokit_2022-12-01_14-59-24.0.zip"
}
```

> The idea here is to record the downloaded index; for example, if robokit_2022-12-01_14-59-24.2.zip has been downloaded, the next request starts from subscript 3: `{"index": 3}`.

## File format

The .zip Compressed Packet contains a .rawmap file in the format of rbk::protocol::Message_MapLog.

> Note: An image on the original page could not be exported (viewable only in Feishu Docs).

It can be parsed with:

```cpp
auto mapLog = new rbk::protocol::Message_MapLog
mapLog->ParseFromString(std::string(file_contents));
```

### Message_MapLog

```protobuf
syntax = "proto3";

package rbk.protocol;

import "google/protobuf/wrappers.proto";
import "message_header.proto";
import "message_imu.proto";
import "message_gnss.proto";
import "message_localization.proto";

message Message_MapLogData {
  double robot_odo_x = 1;
  double robot_odo_y = 2;
  double robot_odo_w = 3;
  repeated double laser_beam_dist = 4;
  repeated double laser_beam_angle = 5;
  repeated double rssi = 6;
  Message_Header header = 7;
}

message Message_MapOdo {
  double timestamp = 1;
  float odo_x = 2;
  float odo_y = 3;
  float odo_w = 4;
  float odo_vx = 5;
  float odo_vy = 6;
  float odo_vw = 7;
}

message Message_MapLogData3D {
  double timestamp = 1;
  repeated float x = 2;
  repeated float y = 3;
  repeated float z = 4;
  repeated uint32 intensity = 5;
  repeated uint32 timeoffset = 6;
  repeated uint32 ring = 7;
  repeated bytes data = 8;
  repeated float firstAzimuth = 9;
  repeated float secondAzimuth = 10;
}

message Message_MapLog {
  double laser_pos_x = 1;
  double laser_pos_y = 2;
  double laser_pos_z = 3; // Due to version limitations, the laser installation angle is set in the system, and the laser height data is taken from laser_istall_height
  double laser_step = 4;
  double laser_range_max = 5;
  repeated Message_MapLogData log_data = 6;
  string laser_name = 7;
  double laser_install_height = 8;
  repeated Message_MapOdo odometer = 9;
  repeated Message_MapLogData3D log_data3d = 10;
  double laser_install_yaw = 11;
  double laser_install_pitch = 12;
  double laser_install_roll = 13;
  repeated Message_IMU imu_data = 14;
  repeated Message_GNSS gnss_data = 15;
  uint32 lasertype = 16; // lasertype = 1---robosense 16  lasertype = 2----robosense helios   lasertype = 3----velodyne 16
  float factor = 17;
  repeated float azimuthcorrection = 18;
  repeated float verticalcorrection = 19;
  repeated Message_AllGNSS all_gnss_data = 20; // Supports multiple antenna devices
  repeated Message_Localization localization_data = 21;
}
```

### Message_IMU

```protobuf
syntax = "proto3";
package rbk.protocol;
import "message_header.proto";

message Message_ImuInstallInfo {
  double x = 1;
  double y = 2;
  double z = 3;
  double qx = 4;
  double qy = 5;
  double qz = 6;
  double qw = 7;
  double SSF = 8;
}

message Message_IMU {
  Message_Header header = 1;
  double yaw = 2;
  double roll = 3;
  double pitch = 4;
  double acc_x = 5;
  double acc_y = 6;
  double acc_z = 7;
  double rot_x = 8;
  double rot_y = 9;
  double rot_z = 10;
  int32 rot_off_x = 11;
  int32 rot_off_y = 12;
  int32 rot_off_z = 13;
  double qx = 14;
  double qy = 15;
  double qz = 16;
  double qw = 17;
  Message_ImuInstallInfo install_info = 18;
}
```

## Stop scanning

Send the following data to the 6101 instruction through port 19210.
