# Writable Status Variable [0x]

> Source: https://seer-group.feishu.cn/wiki/VQVYwiP4zi0C7VkWOPRcQnJZnXg (accessed 2026-07-10)
> Robokit API Protocol > ModbusTcp API

## Coils

The address bits in the protocol all start from 00001, so it is usually necessary to subtract 1 from the address in the ModbusTCP request instruction.

| Function | Address Bit | Remarks |
| --- | --- | --- |
| Relocate at Home Point | 00002 | Write 1 for relocation at Home point (configured in the parameters as robotHome1...5), and the robot will change this address to 0 |
| Confirm that the positioning is correct | 00003 | Write 1 to confirm the correct positioning (after confirmation, the address bit of [3x]00008 will change from 3 to 1. If the address bit of [3x]00008 is not 3, this operation will be invalid), and the robot will change this address to 0 |
| Pause Navigation | 00004 | Write 1 to pause navigation, and the robot will change this address to 0 after receiving it. |
| Continue Navigation | 00005 | Write 1 to continue navigation, and the robot will change this address to 0 |
| Cancel Navigation | 00006 | Write 1 to cancel navigation, and the robot will change the address to 0 after receiving it |
| Seize control | 00010 | Write 1 to the robot's own preemption control right. After receiving it, the robot will change this address to 0 |
| Release control | 00011 | Write 1 to release control to the scheduling system. After receiving this, the robot will change this address to 0 |
| Pre-loading on the left side of the roller (belt) | 00012 | After writing 1, the left pre-loading operation starts. After receiving the signal, the robot will change this address to 0 (the roller must be normal; otherwise, it is invalid, the same below. After writing the instruction, you can query the status of the roller through [3x]00062 to confirm whether the instruction has been executed) |
| Pre-loading on the right side of the roller (belt) | 00013 | After writing 1, the right-side pre-loading operation starts, and the robot will change this address to 0 |
| Roller (Belt) Left-Side Loading | 00015 | After writing 1, the left loading operation starts, and the robot will change this address to 0 |
| Roller (Belt) Left-Side Unloading | 00016 | After writing 1, the left-side blanking operation starts, and the robot will change this address to 0 |
| Roller (Belt) Right-Side Loading | 00017 | After writing 1, the right-side loading operation starts, and the robot will change this address to 0 |
| Roller (Belt) Right-Side Unloading | 00018 | After writing 1, the right-side blanking operation starts, and the robot will change this address to 0 |
| Roller (belt) stopped | 00019 | After writing 1, the roller (belt) will stop, and the robot will change this address to 0 |
| DO 0 is set to low level | 00020 | Write 1 to set DO 0 to low level. After receiving this, the robot will change the address to 0. For the specific DO status, please refer to the read-only status variable. |
| DO 1 is set to low level | 00021 | Same as above |
| DO 2 is set to low level | 00022 | Same as above |
| DO 3 is set to low level | 00023 | Same as above |
| DO 4 is set to low level | 00024 | Same as above |
| DO 5 is set to low level | 00025 | Same as above |
| DO 6 is set to low level | 00026 | Same as above |
| DO 7 is set to low level | 00027 | Same as above |
| DO 8 is set to low level | 00028 | Same as above |
| DO 9 is set to low level | 00029 | Same as above |
| DO 10 Set to Low Level | 00030 | Same as above |
| DO 11 is set to low level | 00031 | Same as above |
| DO 12 is set to low level | 00032 | Same as above |
| DO 13 is set to low level | 00033 | Same as above |
| DO 14 is set to low level | 00034 | Same as above |
| DO 15 is set to low level | 00035 | Same as above |
| ... | ... | Same as above |
| DO 39 is set to low level | 00059 | Same as above |
| DO 0 is set to high level | 00060 | Write 1 to set DO 0 to high level. After receiving this, the robot will change the address to 0. For the specific DO status, please query the read-only status variable |
| DO 1 is set to high level | 00061 | Same as above |
| DO 2 Set to High Level | 00062 | Same as above |
| DO 3 is set to high level | 00063 | Same as above |
| DO 4 is set to high level | 00064 | Same as above |
| DO 5 is set to high level | 00065 | Same as above |
| DO 6 is set to high level | 00066 | Same as above |
| DO 7 is set to high level | 00067 | Same as above |
| DO 8 is set to high level | 00068 | Same as above |
| DO 9 Set to High Level | 00069 | Same as above |
| DO 10 Set to High Level | 00070 | Same as above |
| DO 11 is set to high level | 00071 | Same as above |
| DO 12 is set to high level | 00072 | Same as above |
| DO 13 is set to high level | 00073 | Same as above |
| DO 14 is set to high level | 00074 | Same as above |
| DO 15 is set to high level | 00075 | Same as above |
| ... | ... | Same as above |
| DO 39 is set to high level | 00099 | Same as above |
| Clear load status | 00131 | After writing 1, clear the payload status. After receiving this, the robot will change the address to 0 |
| DO 40 is set to low level | 00132 | Write 1 to set DO 40 to low level. After receiving it, the robot will change this address to 0. For the specific DO status, please query the read-only status variable |
| DO 41 is set to low level | 00133 | Same as above |
| DO 42 is set to low level | 00134 | Same as above |
| DO 43 is set to low level | 00135 | Same as above |
| DO 44 is set to low level | 00136 | Same as above |
| ... | ... | Same as above |
| DO 79 is set to low level | 00171 | Same as above |
| DO 40 is set to high level | 00172 | Write 1 to set DO 0 to high level. After receiving this, the robot will change the address to 0. For the specific DO status, please query the read-only status variable |
| DO 41 is set to high level | 00173 | Same as above |
| ... | ... | Same as above |
| DO 79 is set to high level | 00211 | Same as above |
| ... | ... | ... |

> Warning: [0x] 00100-00109 are status quantities for internal use by the robot, please do not read or write.

> [0x] 00110-00127 is available for users to freely use.
