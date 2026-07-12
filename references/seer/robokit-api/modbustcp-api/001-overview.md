# Overview

> Source: https://seer-group.feishu.cn/wiki/Rr4rwMsSxicptMk4m7WcvFf9nWc (accessed 2026-07-10)
> Robokit API Protocol > ModbusTcp API

## About Modbus

The Modbus TCP service of the robot can be accessed via both the intranet IP (192.168.192.5) and the extranet IP. The network port uses the standard Modbus port 502. During operation, external devices act as the master device, while the robot acts as the slave device for communication. External devices are responsible for pulling data from the robot.

Theoretically, the number of external devices communicating with the robot simultaneously via Modbus is unlimited. Each external device is handled by a separate process. As long as the connection is successful, data can be read from or written to the robot. Setting modbusSlaveId to -1 in the robot parameter configuration indicates that the slaveid of Modbus messages is not checked.

To prevent anomalies caused by high-speed data read and write operations, the robot uses data caching during communication. It is possible that within a very short period, the information obtained by Modbus may not match the actual state of the robot. Please avoid high-speed data read and write operations.

## How to use Modbus RTU?

### Overview

Modbus industrial fieldbus can be mainly divided into two types according to different implementation methods at the data link layer: Modbus Serial (RTU, ASCII) and TCP.

### Modbus Serial Bus

The implementation of Modbus serial bus is mainly achieved through serial communication, with no special requirements or restrictions on the communication method. Mainstream serial physical buses are all acceptable, such as RS232, RS422, RS485, etc. The communication mode of the serial bus is the leader/follower communication mode (the follower will not send any messages to the leader unless accessed, and followers cannot communicate with each other); the host has two communication modes with the follower (broadcast and unicast, which we will explain in detail in the message format below)

### Modbus RTU

#### Detailed Explanation of Leader/Follower Communication

Note that Modbus followers have a unique follower node address on the network. The addressing range of the leader is (0 - 255), where 0 represents the broadcast address. The specific address allocation is as follows:

[image]

The message format of Modbus RTU is as follows

[image]

> Note: In the Modbus serial communication mode, this follower station address must be set; otherwise, communication mapping cannot be performed.

### Modbus ASCII

Modbus ASCII only has a better transmission speed than RTU mode at the same baud rate; other differences will not be elaborated on here.

### Modbus TCP

#### Summary

Modbus TCP is the implementation of the Modbus protocol in the Server/Client and the implementation of the Modbus protocol at the TCP/IP layer. (Note: Since it is implemented at the TCP/IP layer, communication is achieved through the network layer in TCP/IP, which is a request/response communication mode.) Communication and access can be carried out between corresponding sites.

#### Message Format of Modbus TCP

As shown in the figure below, the implementation of Modbus TCP involves adding a message header and removing the CRC check bit (because TCP/IP ensures the reliability of transmission)

[image]

### Modbus RTU to Modbus TCP Conversion

#### Topology and Precautions for Conversion

For users who need to use Modbus RTU to control robots, it involves the conversion from serial to TCP protocol, so a gateway device is required to perform IP address mapping, and this gateway device needs to have the function of modifying the RTU address (the address must be set correctly; otherwise, there will be a problem where multiple devices on the bus cannot exchange message data with the master device).

The converted network topology is as follows:

[image]

When using conversion, the following points should be noted:
1. The gateway device needs to be able to perform wired/wireless IP address mapping (gateway IP - robot IP).
2. The gateway device needs to have the function of setting the address of the RTU site, and the gateway device must be equipped with this function.
3. The slave address needs to be set correctly.
4. The propagation mode of the message requires setting up gateway devices (Note: In RTU mode, the slave station address must be set).

#### Client Error Case Explanation

The above topological structure represents the issues that occurred at the client site, and in subsequent projects, we need to avoid the above precautions.

## Object types

There are a total of the following four object types in the Modbus protocol:

| Object Type | Description | Access Method | Size | Address Range |
| --- | --- | --- | --- | --- |
| Coils | Writable state variable | Readable and writable | 1 bit | 0x |
| Discrete inputs | Read-only state variable | Read-only | 1 bit | 1x |
| Holding registers | Writable Register | Readable and writable | 16 bits | 4x |
| Input registers | Read-only register | Read-only | 16 bits | 3x |

## Integer

Some robot data is 32-bit integers, but Modbus's Holding register or Input register is only 16-bit. Therefore, when representing integer registers, two Holding registers (Input registers) are used to represent a 32-bit integer. The two Holding registers are arranged in Little Endian byte swap mode. This method is also used in other places where 32-bit integer numbers need to be represented. For 16-bit integers, a single register is directly used for representation.

## Float

The 32-bit floating-point numbers in the robot's registers are also arranged and represented using the Little Endian byte swap method with two registers, as shown in the following figure:

[image]

## Address Offset

Due to certain historical reasons, when some external devices send addresses, the address received by the Modbus server level will be decremented by 1. For example, when sending data to address 40001, the actual address operated on is 40000. This situation can be corrected by adding an address offset. For instance, the simulation software in the following text has set an address offset, as shown in the figure below:

[image]

## Simulation Test Software

Next, use Modbus Poll software to conduct a Simulation Test.

> Note: An embedded element on the original page could not be exported (viewable only in Feishu Docs).

Tool address (VPN required): https://github.com/seer-robotics/Robokit-Modbus

### Software Introduction

[image]

Modbus Poll is a highly excellent third-party paid software. However, the software offers a one-month probation period, during which each connection duration must not exceed 10 minutes. Nevertheless, after a 10-minute connection, you can save the file and restart the software to operate again.
The license of this software is priced at $129 (single license) on its official website. If necessary, you may consider purchasing it. If you find a better free testing software, you are welcome to recommend it to us.

### Data Introduction

[image]

The materials include the Modbus Poll 64-bit software installation package (ModbusPollSetup64Bit.exe), a project file: Seer_Modbus.mbw, and four configuration files in .mbp format. After installing the Modbus Poll software, you can double-click Seer_Modbus.mbw to open the project file. When opening the project file, the four configuration files will be opened simultaneously.

[image]

After opening the project, you can see the contents of four configuration files:
- seer_status1.mbp : Robot Status 1
- seer_status2.mbp : Robot Status 2
- seer_command1.mbp : Robot Command 1
- seer_command2.mbp : Robot Command 2

## Establish a connection with the robot

### Use Modbus Poll to establish a connection

In the Modbus Poll menu, select Connection, Connect... to start establishing a connection.

[image]

After clicking the link, a window prompt as shown in the figure below will pop up to prompt for registration. You can directly click OK to skip registration and purchase the License later.

[image]

During the subsequent connection setup, select Modbus TCP/IP from the Connection drop-down menu, and fill in the actual IP address of the robot (if connecting to the robot's internal LAN via Ethernet cable, fill in 192.168.192.5). Fill in 502 for the Server Port, then click OK to establish the connection.

[image]

After establishing the connection, you can see the robot's data in the table (as shown below). The detailed meanings of the data have been annotated in the table, and you can also refer to the detailed description in the following text:

[image]

## Use Modbus to control the robot

### Confirm that the positioning is correct

Before navigating the robot, please first confirm that the positioning is correct, as shown in the figure below (you can also operate through Roboshop):

[image]

### Path Navigation

In seer_command1.mbp, find the cell after the robot has navigated to the target station via path, double-click it, fill in the number 10 of the station to be visited, and then click Send to make the robot navigate to Station 10 via path. After receiving the data, the robot will immediately change the address bit to 0.

> Note: The station number here is the station number in the Roboshop map with the prefix removed, for example LM10 with the prefix removed is 10, LM101 with the prefix removed is 101.

[image]

> Note: After issuing the navigation command, you can check the navigation status through the following address bits to determine whether the navigation is completed.

[image]

### Pause Navigation

Changing Value to On(1) will pause navigation. After receiving the instruction, the robot will immediately change the address bit to Off(0).

[image]

### Send open-loop speed

The following figure shows the robot moving in the x-direction of the robot (i.e., moving forward) at an open-loop speed of 0.3 m/s. Changing the value back to 0 will stop the robot.

[image]

### Set DO

As shown in the figure below, DO 0 can be set to low level, and the robot will immediately change the address to Off(0) after receiving the instruction.

[image]

## Write code for Modbus communication

Recommended Modbus libraries for each language are as follows:

1. C/C++: libmodbus, Qt Modbus
2. Python: pyModbusTCP
3. Java: jamod
4. C#: NModbus4
5. Javascript: modbus-serial

## Using PLC for Modbus communication

Recommended models are as follows:
- Siemens SIEMENS S7-300/400/1200
- Delta DVP12SE + Expansion Module DVP16SP

## Other

> Warning: For all non-read-only addresses, they are only available in standalone mode (i.e., when the robot is not controlled by the scheduling system).

If you would like to learn more about Seer Modbus or receive further technical support, please contact us
