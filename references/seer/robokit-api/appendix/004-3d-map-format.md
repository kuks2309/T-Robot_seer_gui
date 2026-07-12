# 3D Map Format

> Source: https://seer-group.feishu.cn/wiki/FLw5wABA4i83SnkYydacvEZRnvg (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Appendix

## 1. File Format

The 3D map has a suffix of smap, which is actually a Compressed Packet containing three files:

- info.json
- 0.smap
- 0.3dsmap

Used to describe the map and its metadata. All three files should be located in the root directory of the Compressed Packet.

## 2. Document Description

### 2.1 info.json

- **Type**: JSON formatted text file
- **Function**: Store basic information of data packets
- **JSON data**:

| Field Name | Type | Description | Defaultable |
|---|---|---|---|
| zipName | string | 20250606165847531-3D | No |

Example:

```json
{
    "zipName": "20250606165847531-3D"
}
```

### 2.2 0.smap

- **Type**: JSON formatted text file
- **Content**: 2D format map, see Appendix C: Map Format

---

### 2.3 0.3dsmap File

- **Type**: Binary file serialized by ProtoBuf
- **Content**: 3D Map Information
- **Format**: Message_Map3D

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
  double laser_pos_z = 3;//Due to version reasons, the settings include the laser installation yaw angle, and the laser height data is taken from laser_install_height.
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
  repeated Message_AllGNSS all_gnss_data = 20; // Supports multiple antenna devices.
  repeated Message_Localization localization_data = 21;
}

message Message_MapProperty {
  string key = 1;
  string type = 2; //If type = "json", it indicates that string_value contains a JSON string for future extensibility.
  bytes value = 3; // for backward compatibility
  oneof oneof_value {
    string string_value = 4;
    bool bool_value = 5;
    int32 int32_value = 6;
    uint32 uint32_value = 7;
    int64 int64_value = 8;
    uint64 uint64_value = 9;
    float float_value = 10;
    double double_value = 11;
    bytes bytes_value = 12;
  }
  string tag = 13; //Scheduling scenario specific: indicates that the key applies to a designated robot group (e.g., "group:test_1,group1:test_2,group2"). If left empty, it applies to all robots.
}

message Message_MapPos {
  double x = 1;
  double y = 2;
  double z = 3;
}

message Message_MapRSSIPos {
  double x = 1;
  double y = 2;
}

message Message_ReflectorPos {
  string type = 1;
  double width = 2;
  double x = 3;
  double y = 4;
  uint32 creation_method = 5;//Creation method: (0: manually added, 1: generated during mapping, 2: modified)
}

message Message_LiveRefPos {
  repeated Message_ReflectorPos ref_pos = 1;
}
message Message_tagPos {
  uint32 tag_value = 1;
  double x = 2 ;
  double y = 3;
  double angle = 4 ;
  bool is_DMT_detected = 5;
  double z = 6;
  double qx = 7;
  double qy = 8;
  double qz = 9;
  double qw = 10;
  double variance = 11;
  string class_name = 12;  //2DTAG,3DTAG
  repeated Message_MapProperty property = 13;
}

message Message_MapLine {
  Message_MapPos start_pos = 1;
  Message_MapPos end_pos = 2;
}

message Message_MapHeader {
  string map_type = 1;    //type of map: 2D-Map or 3D-Map
  string map_name = 2;    //name of map: the map file name
  Message_MapPos min_pos = 3;
  Message_MapPos max_pos = 4;
  double resolution = 5; //unit: m
  string version = 8;
}

message Message_MapAttribute {
  string description = 1; // description of the this class
  uint32 color_pen = 2;
  uint32 color_brush = 3;
  uint32 color_font = 4;
}

message Message_AdvancedPoint {
  string class_name = 1;    //the class_name from the Message_AdvancedObjectDefine
  string instance_name = 2; // the name of this instance
  Message_MapPos pos = 3;
  double dir = 4;
  repeated Message_MapProperty property = 5; // write in json
  bool ignore_dir = 6;
  bytes desc = 8;
  Message_MapAttribute attribute = 10;
}

message Message_AdvancedLine {
  string class_name = 1;   //the class_name from the Message_AdvancedObjectDefine
  string instance_name = 2;// the name of this instance
  Message_MapLine line = 3;
  repeated Message_MapProperty property = 4; // write in json
  bytes desc = 8;
  Message_MapAttribute attribute = 10;
}

message Message_AdvancedCurve {
  string class_name = 1;   //the class_name from the Message_AdvancedObjectDefine
  string instance_name = 2;// the name of this instance
  Message_AdvancedPoint start_pos = 3;
  Message_AdvancedPoint end_pos = 4;
  Message_MapPos control_pos1 = 5;
  Message_MapPos control_pos2 = 6;
  repeated Message_MapProperty property = 7; // write in json
  bytes desc = 8;
  Message_MapPos control_pos3 = 9;
  Message_MapPos control_pos4 = 10;
  repeated Message_Device devices = 12;
  Message_MapAttribute attribute = 15;
}

message Message_AdvancedArea {
  string class_name = 1;//the class_name from the Message_AdvancedObjectDefine
  string instance_name = 2;// the name of this instance
  repeated Message_MapPos pos_group = 3; // usually four lines in a group
  double dir = 4;
  repeated Message_MapProperty property = 5; // write in json
  bytes desc = 8;
  repeated Message_Device devices = 10;
  Message_MapAttribute attribute = 15;
}

message Message_VirtualLineList {
  repeated Message_MapLine virtual_map_line = 1;
}

message Message_LaserDevice {
  uint32 id = 1;
  repeated Message_MapPos laser_margin_pos = 2;
}

message Message_Device {
  string model_name = 1;
  repeated Message_LaserDevice laser_devices = 5;
  repeated double ultrasonic_dist = 6; // dist = -1 means not used
  repeated double fallingdown_dist = 7; // dist = -1 means not used
}

message Message_PatrolRouteStation {
  string id = 1;
}

message Message_PatrolRoute {
  string name = 1;
  repeated Message_PatrolRouteStation station_list = 2;
  google.protobuf.DoubleValue max_speed = 4;
  google.protobuf.DoubleValue max_acc = 5;
  google.protobuf.DoubleValue max_rot = 6;
  google.protobuf.DoubleValue max_rot_acc = 7;
  bytes desc = 8;
  google.protobuf.DoubleValue max_dec = 9;
  google.protobuf.DoubleValue max_rot_dec = 10;
}

message Message_Primitive {
  string class_name = 1;   //the class_name from the Message_AdvancedObjectDefine
  string instance_name = 2;// the name of this instance
  Message_AdvancedPoint start_pos = 3;
  Message_AdvancedPoint end_pos = 4;
  repeated Message_MapPos control_pos_list = 5;
  repeated Message_MapProperty property = 6; // write in json
  bytes desc = 7;
  Message_MapAttribute attribute = 8;
}

message Message_ExternalDevice {
  string class_name = 1;   //the class_name from the Message_AdvancedObjectDefine
  string instance_name = 2;// the name of this instance
  bool is_enabled = 3;
  repeated Message_MapProperty property = 4; // write in json
  bytes desc = 5;
  Message_MapAttribute attribute = 6;
}

message Message_BinLocation {// Bin
  string class_name = 1;                        // Bin class name
  string instance_name = 2;                     // Bin unique identifier
  string group_name = 3;                        // Storage zone name // Deprecated, moved to message_rds_scene.proto
  string point_name = 4;                        // Associated point name
  Message_MapPos pos = 5;
  repeated Message_MapProperty property = 6;    // Extended properties
  bytes desc = 7;
  Message_MapAttribute attribute = 8;
}

message Message_BinLocations {// Bin array (bins with same x,y coordinates grouped into one array)
  repeated Message_BinLocation bin_location_list = 1;// Bins
}

message Message_Map {
  string map_directory = 1;
  Message_MapHeader header = 2;
  repeated Message_MapPos normal_pos_list = 3;              // Regular points
  repeated Message_MapLine normal_line_list = 4;            // Regular lines
  repeated Message_MapPos normal_pos3d_list = 5;            // Regular 3D point cloud
  repeated Message_AdvancedPoint advanced_point_list = 6;   // Stations
  repeated Message_AdvancedLine  advanced_line_list = 7;    // No-entry lines
  repeated Message_AdvancedCurve advanced_curve_list = 8;   // Connection lines
  repeated Message_AdvancedArea  advanced_area_list = 9;    // Advanced areas
  repeated Message_PatrolRoute patrol_route_list = 10;      // Patrol routes
  repeated Message_MapRSSIPos rssi_pos_list = 11;           // Reflector points
  repeated Message_ReflectorPos reflector_pos_list = 12;    // Reflectors/reflector pillars
  repeated Message_tagPos tag_pos_list = 13;                // QR codes
  repeated Message_Primitive primitive_list = 14;           // Primitives
  repeated Message_ExternalDevice external_device_list = 15; // External devices
  repeated Message_BinLocations bin_locations_list = 16;     // Bins

  repeated Message_MapProperty user_data = 100;              // Supports custom properties in maps
}

message Message_Map3D {
  string map_directory = 1;
  Message_MapHeader header = 2;
  repeated Message_MapPos normal_pos3d_list = 3;            // Regular 3D point cloud
  FeatureMap3D feature_map_3d = 4;                          // 3D feature map
}

// =================== Multi-line laser feature localization related begin
message Vec3f {
  float x = 1;
  float y = 2;
  float z = 3;
}

message Vec3i {
  int32 x = 1;
  int32 y = 2;
  int32 z = 3;
}

message FeatureMapParams {
  // Standard deviation of laser ranging measurement, unit: m
  float ranging_sigma = 1;
  // Standard deviation of laser angle measurement, unit: deg
  float angle_sigma = 2;
  // Maximum voxel edge length, unit: m
  float max_voxel_size = 3;
  // Maximum number of voxel layers
  uint32 max_layer = 4;
  // Point threshold for stopping plane covariance updates
  uint32 cov_fixed_pts_num = 5;
  // Point threshold for stopping plane updates
  uint32 plane_fixed_pts_num = 6;
  // Minimum eigenvalue threshold for valid plane covariance
  float plane_min_eigen_value = 7;
  // Minimum points required for plane evaluation per voxel layer
  repeated int32 each_layer_least_pts_num = 8;
}

message FeatureMapPlane {
  // Plane centroid
  Vec3f center = 1;
  // Plane normal vector
  Vec3f normal = 2;
  // Plane equation Ax + By + Cz + D = 0
  float d = 3;
  // Evaluated plane radius
  float radius = 4;
  // Plane covariance 6x6
  repeated float plane_cov = 5;
}

message OctoTree {
  // Corresponding plane ID
  uint32 plane_id = 1;
  // Child node sequence, from outermost to current layer
  // -1 indicates no child nodes at current layer
  repeated int32 child_id_list = 2;
}

// Octree container for current position, may contain many child nodes
message OctoTrees {
  repeated OctoTree octo_tree = 1;
}

message FeatureMap3D {
  FeatureMapParams params = 1;
  repeated FeatureMapPlane planes = 2;
  repeated OctoTrees octo_trees = 3;
  // Outermost octree locations
  repeated Vec3i voxel_locs = 4;
}
// end Multi-line laser feature localization related ===================
```

> Note: In the original page, the `Message_MapProperty` message is missing its closing brace and the `Message_BinLocation` definition is preceded by a stray inline code marker; both are corrected above without changing any field definitions.
