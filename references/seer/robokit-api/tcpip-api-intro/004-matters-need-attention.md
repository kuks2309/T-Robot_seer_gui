# Matters Need Attention

> Source: https://seer-group.feishu.cn/wiki/I3GawYdLViXQF6kkeHucxqW3nSh (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Overview

1. International units are used, such as m, rad, m/s, etc, except those of some specified values.
2. The API number of response is the API number of request + 10000 (0x2710), and the request corresponds to the response respectively.
3. Avoid sending any non-ACSII characters, especially operations related to map names, because map names containing Chinese characters will be considered illegal.
4. The order of the keys in the JSON Object returned in each data area is not guaranteed, because JSON does not specify this.
5. If there is a key-value in the JSON Object which is not mentioned in the API response data area, you can ignore it directly.
