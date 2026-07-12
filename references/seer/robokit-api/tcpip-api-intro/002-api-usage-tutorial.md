# API Usage Tutorial

> Source: https://seer-group.feishu.cn/wiki/P8R0wXFGTiqx4TkaotRcU0F2n4b (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API

This guide introduces the use of this TCP API protocol to control the robot for continuous path navigation (This is the most common way).

## Path Navigation Process

1. Start the Robot
2. Wait for the robot to boot complete (After the robot is successfully connected using TCP, the boot is completed)
3. Perform relocation 2002
4. Query location status and wait for relocating completion 1021
5. Confirm Positioning Correct 2003 ( 3.4.6.18 versions above do not need to call the Confirm Positioning API again )
6. Perform path navigation 3051
7. Query navigation status and wait for navigation to complete 1020
8. Repeat steps 6 and 7 to achieve continuous path navigation

> Note:
> If the location was correct and did not move after the robot was turned off the last time, then step 3 can be omitted after the robot is turned on. After querying that the relocating is completed, directly confirm that the location is correct.
