# Query Robot Support Calibration List

> Source: https://seer-group.feishu.cn/wiki/NWQnwEua8ifFPokEwPoc2vX2ngc (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Code**: 1509
- **Name**: ROBOT_STATUS_CALIB_SUPPORT_LIST_REQ
- **Description**: Query robot support calibration list.

## Response

- **Code**: 11509
- **Name**: ROBOT_STATUS_CALIB_SUPPORT_LIST_RES
- **Description**: Response to query the robot support calibration list.
- **JSON data area**: See below.

```json
{
    "calib_list":[
        {
            "calib_type":1, //Calibration type
            "device_name":"laser1", //Device name
            "is_auto":true,  //false:Human intervention is required. true:No human intervention is required.
            "text":"laser1", //Prompt field
            "desc":"calib laser1", //Prompt field
            "is_calibrated":false,   //false:Not calibrated. true:Calibrated.
            "available":true, //Whether calibration is available, true:Yes false:No
            "priority_type":0, //Priority for calibration, the smaller the value, the higher the priority.
            "layout":"SinSteer_1", //The prompt message displayed after the calibration item.
            "hasPlot":true //Whether there is a calibration plot, true: Yes false: None
        }
    ]
}
```

### Note 1: Calibration type

```cpp
//Movement types
enum CalibMoveType
{
    NoCalibMove = 0,//No calib task
    LaserOdomCalib = 1,//Laser(Loc sensor)-Odom calibration
    IMUInitCalib = 2,//IMU initial calibration
    LocCameraCalib = 3,//PGV external parameters calibration
    RealSenseManualCalib = 4,//Manual calib type for RealSense-435-USB
    BiSteerACOffsetCalib = 5,//(AC) Steering angle offset calibration for bisteer vehicles
    LaserCalibBasedonOdom = 6,//Calibration of external parameters of laser based on accurate odometry
    PGVCalib = 7,//PGV calibration based on odometer
    TempSteerOffsetCalib = 8,//temporal test for measuring steer offset
    SteerRangeCalib = 9,//Steer angle range calibration
    OmniRollerAngleCalib = 10,//Roller angle (the angle from wheel axis to roller axis) calibration
    SteerPiecewiseCalib = 11,//Piecewise laser-odometer calibration for steer vehicle
    RepeatedLaserOdomCalib = 12,//repeatedly execute laser-odom calibration to collect data
    CalibInteractTest = 13,//test for interact mechanism in Message_CalibStatus
    CameraManualCalib =14,//manual calibration for camera (directly call service of MultiDcamera)
    BiSteerDCOffsetCalib=15,//(DC) Steering angle offset calibration for bisteer vehicles
    PGVOdomCalib=16,//PGV-odometer calibration for differential vehicles with only PGV as localizaiton sensor
    PGVRangeCalib=17,//PGV x/yRange calibration
    ForkTestMove=18,//Test move for fork characteristics identification under certain load
    GNSSCalib=19,//External parameters calibration for GNSS device
    ArmCameraHandEyeCalib=20,//Hand-eye calibration for cameras mounted on manipulator
    CameraInternalCalib=21,//Internal parameters calibration for cameras mounted on manipulator
    IMUCalibNoRotInPlace=22,//IMU initial calibration for vehicles that CANNOT rotate in place
    OmniLaserOdomCalib=23,//Laser-Odom calibration for omni vehicles
    OdomLocCompareTest=24,//Odometer-localization trajectory comparision test
    ChargerManualCalib=25,//Manually input the position correction of the charger
    OpticalOdomCalib=26,//Optical-odometer calibration
    BiSteerLaserOdomCalib = 27, //BiSteer Laser-odom calibration
    ForceSensorCalib=28, //Force sensor offset calibration
    IRCameraExtrinsicCalib = 29, // IR Camera Extrinsic calibration
    SinSteerYAxisManualCalib = 30,//Single steer Y direction coordinate manual calibration
    SinSteerOffsetFileOverwriteManualCalib = 31,//Single steer offset file overwrite manual calibration
    SinSteerZeroOffsetAutoCalib = 32,//Single steer offset when at 0 degree automatic calibration
    SinSteerXAxisManualCalib = 33,//Single steer X direction coordinate manual calibration
    SinSteerOffsetFileManualCalib=34,//Single steer set or get steer offset file manual calibration
    SinSteerLaserYawManualCalib = 35,//Single steer laser Yaw manual calibration
    SinSteerReachdistManualCalib = 36,//Single steer Reachdist manual calibration
    SinSteerLaserXYManualCalib = 37,//Single steer laser XY manual calibration
    SinSteerCheckManualCalibResults = 38,//Single steer check manual calibration results
    ObsLaserCalib=39,//Obstacle avoidance laser calibration
    SinSteerWheelbaseShiftCalib=40,//Single steer wheelbase shift calibration
};
```

### Note 2: Calibration priority

```cpp
//Calibration priority
enum CalibPriotity
{
    BasicHardwareCalib = 0,//SteerRangeCalib
    OdometerCalib = 2,//LaserOdomCalib, BiSteerOffsetCalib, OmniRollerAngleCalib, SinSteerManualCalib
    SubOdometerCalib = 3,//for BiSteerDCOffsetCalib
    AuxOdometerCalib = 4,//TempSteerOffsetCalib
    AuxSensorCalib = 5,//ArmCameraInternalCalib
    ExternParaCalib = 6,//IMUInitCalib, LocCameraCalib, RealSenseManualCalib, LaserCalibBasedonOdom, PGVCalib, ArmCameraHandEyeCalib
    TestCalib = 100//TempRotCenterCal, RepeatedLaserOdomCalib
};
```
