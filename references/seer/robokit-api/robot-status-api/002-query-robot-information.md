# Query Robot Information

> Source: https://seer-group.feishu.cn/wiki/V5AHw0UO5itVi8kf8GicNt9nnyc (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Status API

## Request

- **Number**: 1000 (0x03E8)
- **Name**: robot_status_info_req
- **Description**: Query robot information
- **JSON Data Area**: None

### Request Example

Data area length is 0, only contains the packet header:

```
5A 01 00 01 00 00 00 00 03 E8 00 00 00 00 00 00
```

## Response

- **Number**: 11000 (0x2AF8)
- **Name**: robot_status_info_res
- **Description**: Response for querying robot information
- **JSON Data Area**: See the table below

If there are Attribute–Value Pairs in the JSON Object of the response data area that are not mentioned in the API, they can be directly ignored without needing to concern about their meanings, and this will not be repeated below

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| id | string | Robot ID | is |
| vehicle_id | string | Robot Name | is |
| robot_note | string | Robot Remarks | is |
| version | string | Robokit Version Number | is |
| model | string | Robot Model Name | is |
| dsp_version | string | Firmware Version Number | is |
| gyro_version | string | Gyroscope Version Number | is |
| map_version | string | Map Version Number | is |
| model_version | string | Model Version Number | is |
| netprotocol_version | string | Network Protocol Version Number | is |
| modbus_version | string | ModbusTCP protocol version number | is |
| current_map | string | Current map name | is |
| current_map_md5 | string | Current map MD5 value | is |
| model_md5 | string | Current model MD5 value | is |
| ssid | string | The SSID of the currently connected Wifi (the robot needs to support Wifi connection and is already connected, otherwise it is empty). | is |
| rssi | number | Current signal strength connected to Wifi, 0-100% (the robot needs to support Wifi connection and is already connected, otherwise it is 0). | is |
| ap_addr | string | The mac address of the currently connected AP | is |
| current_ip | string | Current IP (another IP address besides 192.168.192.5) | is |
| MAC | string | MAC address of the Robot Wireless Client dedicated Ethernet interface (for SRC-2000 only valid), format is XXXXXXXXXXXX, no delimiter in the middle | is |
| echoid_type | string | Robot machine code type (used for activation, usually 0x1800) | is |
| echoid | string | Robot machine code | is |
| features | array | Robot functional module<br>Name = Function Module Name<br>Active = whether activated<br>expiry_date = Expiration date (can be default) | is |
| ret_code | number | API error code | is |
| create_on | string | API upload timestamp | is |
| err_msg | string | Error message | is |

### Response Example

Assuming the response content is:

```json
{
  "id": "50307218-7527da15-9bb32e57-0668b14d",
  "version": "v1.1.0",
  "model": "S1",
  "dsp_version": "v1.2.2",
  "map_version": "v1.0.0",
  "model_version": "v1.1.0",
  "netprotocol_version": "v1.2.0"
}
```

Adding the header, there are a total of 163 (0xA3) bytes (Byte), so the response content is:

```
5A 01 00 01 00 00 00 93 2A F8 00 00 00 00 00 00
7B 22 69 64 22 3A 22 53 30 30 31 22 2C 22 76 65 72 73 69 6F 6E 22 3A 22 76 31 2E 31 2E 30 22 2C 22 6D 6F 64 65 6C 22 3A 22 53 31 22 2C 22 64 73 70 5F 76 65 72 73 69 6F 6E 22 3A 22 76 31 2E 32 2E 32 22 2C 22 6D 61 70 5F 76 65 72 73 69 6F 6E 22 3A 22 76 31 2E 30 2E 30 22 2C 22 6D 6F 64 65 6C 5F 76 65 72 73 69 6F 6E 22 3A 22 76 31 2E 31 2E 30 22 2C 22 6E 65 74 70 72 6F 74 6F 63 6F 6C 5F 76 65 72 73 69 6F 6E 22 3A 22 76 31 2E 32 2E 30 22 7D
```
