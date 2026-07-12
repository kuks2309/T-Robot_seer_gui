# Read-only Status Variable [1x]

> Source: https://seer-group.feishu.cn/wiki/YkGXw6V3kiReplkuHkWcYARbnfb (accessed 2026-07-10)
> Robokit API Protocol > ModbusTcp API

## Discrete inputs

The address bits in the protocol all start from 00001, so it is usually necessary to subtract 1 from the address in the ModbusTCP request instruction.

| Function | Address Bit | Remarks |
| --- | --- | --- |
| Whether to decelerate | 00001 | 0 = no deceleration, 1 = deceleration |
| Is it blocked? | 00002 | 0 = Unblocked, 1 = Blocked |
| Is it charging? | 00003 | 0 = Not Charging, 1 = Charging |
| Is it an emergency stop? | 00004 | 0 = No emergency stop, 1 = Emergency stop |
| Whether to brake | 00005 | 0 = No brake, 1 = Brake,<br>Only meaningful for robots equipped with brakes |
| Is the fork in place? | 00006 | 0 = Not in place, 1 = In place |
| Control mode of forklift | 00007 | Switched via the physical button on the forklift,<br>0 = Manual control (steering wheel driving),<br>1 = Automatic control (controller control) |
| Is there a Fatal? | 00008 | 0 = None, 1 = Yes |
| Is there an Error? | 00009 | 0 = None, 1 = Yes |
| Is there a Warning | 00010 | 0 = None, 1 = Yes |
| Is the jacking mechanism enabled? | 00011 | 0 = Disabled, 1 = Enabled |
| Whether the jacking mechanism is in emergency stop | 00012 | 0 = No emergency stop, 1 = Emergency stop |
| Is there material in the jacking mechanism? | 00013 | 0 = None, 1 = Yes |
| Whether the roller (belt) is enabled | 00014 | 0 = Disabled, 1 = Enabled |
| Whether the roller (belt) has an emergency stop | 00015 | 0 = No emergency stop, 1 = Emergency stop |
| Is there material on the roller (belt)? | 00016 | 0 = None, 1 = Present (material is considered present if any of phototubes 1, 2, or 3 is triggered) |
| Is the robot carrying goods? | 00017 | 0 = Unloaded, 1 = Loading |
| Is the chassis stationary? | 00019 | 0 = No, 1 = Yes |
| DI 0 | 00020 | 0 = Low level, 1 = High level |
| DI 1 | 00021 | 0 = Low level, 1 = High level |
| DI 2 | 00022 | 0 = Low level, 1 = High level |
| DI 3 | 00023 | 0 = Low level, 1 = High level |
| DI 4 | 00024 | 0 = Low level, 1 = High level |
| DI 5 | 00025 | 0 = Low level, 1 = High level |
| DI 6 | 00026 | 0 = Low level, 1 = High level |
| DI 7 | 00027 | 0 = Low level, 1 = High level |
| DI 8 | 00028 | 0 = Low level, 1 = High level |
| DI 9 | 00029 | 0 = Low level, 1 = High level |
| DI 10 | 00030 | 0 = Low level, 1 = High level |
| DI 11 | 00031 | 0 = Low level, 1 = High level |
| DI 12 | 00032 | 0 = Low level, 1 = High level |
| DI 13 | 00033 | 0 = Low level, 1 = High level |
| DI 14 | 00034 | 0 = Low level, 1 = High level |
| DI 15 | 00035 | 0 = Low level, 1 = High level |
| DO 0 | 00060 | 0 = Low level, 1 = High level |
| DO 1 | 00061 | 0 = Low level, 1 = High level |
| DO 2 | 00062 | 0 = Low level, 1 = High level |
| DO 3 | 00063 | 0 = Low level, 1 = High level |
| DO 4 | 00064 | 0 = Low level, 1 = High level |
| DO 5 | 00065 | 0 = Low level, 1 = High level |
| DO 6 | 00066 | 0 = Low level, 1 = High level |
| DO 7 | 00067 | 0 = Low level, 1 = High level |
| DO 8 | 00068 | 0 = Low level, 1 = High level |
| DO 9 | 00069 | 0 = Low level, 1 = High level |
| DO 10 | 00070 | 0 = Low level, 1 = High level |
| DO 11 | 00071 | 0 = Low level, 1 = High level |
| DO 12 | 00072 | 0 = Low level, 1 = High level |
| DO 13 | 00073 | 0 = Low level, 1 = High level |
| DO 14 | 00074 | 0 = Low level, 1 = High level |
| DO 15 | 00075 | 0 = Low level, 1 = High level |
| DI 0 ~ DI 81 | 00300 ~ 00381 | 0 = Low level, 1 = High level |
| DO 0 ~ DO 80 | 00400 ~ 00480 | 0 = Low level, 1 = High level |
| ... | ... | ... |
