# Model File Format

> Source: https://seer-group.feishu.cn/wiki/FQk2woRmLiedzNkCRwxc6Ihxnud (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Appendix

## Brief

.model model file format is a custom file type developed by our company. It is essentially a standard JSON-formatted text file and is human-readable. You can open it using text editing software such as VS Code or Sublime Text to view the specific file contents. Here is an example:

```json
{"model":"AMB-150","deviceTypes":[{"ord":0,"name":"ChooseAGV","desc":"6YCJ6L2m5p2D5YC8","maxCount":1,"devices":[{"name":"ChooseAGV","desc":"6YCJ6L2m5p2D5YC8","isDisplay":true,"isEnabled":true,"deviceParams":[{"key":"basic","desc":"5Z+656GA5Y+C5pWw","type":"arrayParam","arrayParam":{"params":[{"key":"distRatio","type":"double","unit":"","desc":"6Led56a75p2D5YC8","cloneEnable":false,"doubleValue":1,"doubleMaxvalue":10000000,"doubleMinvalue":0.001},{"key":"priorityRatio","type":"double","unit":"","desc":"5LyY5YWI57qn5p2D5YC8","cloneEnable":false,"doubleValue":100000,"doubleMaxvalue":100000000,"doubleMinvalue":0.001},{"key":"waitTimeRatio","type":"double","unit":"","desc":"562J5b6F5pe26Ze05p2D5YC8","cloneEnable":false,"doubleValue":1,"doubleMaxvalue":100000000,"doubleMinvalue":0.001}]},"cloneEnable":false}]}]},{"ord":0,"name":"HttpPost","desc":"SFRUUOWbnuWMhQ==","maxCount":100,"devices":[{"name":"HttpPostTemplate","desc":"SFRUUOWbnuWMheaooeadvw==","isDisplay":true,"isEnabled":true,"deviceParams":[{"key":"request","desc":"6K+35rGC5Y+C5pWw","type":"arrayParam","arrayParam":{"params":[{"key":"ip","type":"string","unit":"","desc":"5pyN5Yqh5ZmoSVA=","cloneEnable":false,"stringValue":"127.0.0.1"},{"key":"port","type":"uint32","unit":"","desc":"5pyN5Yqh5Zmo56uv5Y+j","cloneEnable":false,"uint32Value":8787,"uint32Maxvalue":65535,"uint32Minvalue":1},{"key":"path","type":"string","unit":"","desc":"6K+35rGC6Lev5b6E","cloneEnable":false,"stringValue":"/echo"},{"key":"includedFields","type":"string","unit":"","desc":"5YyF5ZCr55qE5a2X5q61","cloneEnable":false,"stringValue":"[\"orderId\", \"orderState\", \"blockId\", \"blockState\", \"location\"]"},{"key":"additionalJSON","type":"json","unit":"","desc":"6ZmE5Yqg5a2X5q61","cloneEnable":false,"stringValue":"{\"type\":\"LOAD\"}"}]},"cloneEnable":false},{"key":"condition","desc":"5oiQ5Yqf5p2h5Lu2","type":"arrayParam","arrayParam":{"params":[{"key":"statusCode","type":"uint32","unit":"","desc":"SFRUUOeKtuaAgeeggQ==","cloneEnable":false,"uint32Value":0,"uint32Maxvalue":99999,"uint32Minvalue":0},{"key":"responseBody","type":"string","unit":"","desc":"","cloneEnable":false,"stringValue":"{\"msg\":\"success\", \"code\":1000}"}]},"cloneEnable":false},{"key":"retry","desc":"6YeN6K+V","type":"arrayParam","arrayParam":{"params":[{"key":"enabled","type":"bool","unit":"","desc":"5ZCv55So6YeN6K+V","cloneEnable":false,"boolValue":false},{"key":"interval","type":"uint32","unit":"s","desc":"6YeN6K+V6Ze06ZqU","cloneEnable":false,"uint32Value":1,"uint32Maxvalue":99999,"uint32Minvalue":1},{"key":"maxTimes","type":"uint32","unit":"","desc":"5pyA5aSn6YeN6K+V5qyh5pWw","cloneEnable":false,"uint32Value":0,"uint32Maxvalue":99999,"uint32Minvalue":0}]},"cloneEnable":false},{"key":"failure","desc":"5aSx6LSl5aSE55CG","type":"arrayParam","arrayParam":{"params":[{"key":"failBlock","type":"bool","unit":"","desc":"5aSx6LSl5pe25L2/QmxvY2vlpLHotKU=","cloneEnable":false,"boolValue":false}]},"cloneEnable":false}]}]},{"ord":0,"name":"JoinOrder","desc":"5ou85ZCI5Y2V","maxCount":1,"devices":[{"name":"JoinOrder","desc":"5ou85ZCI5Y2V","isDisplay":true,"isEnabled":true,"deviceParams":[{"key":"basic","desc":"5Z+656GA5Y+C5pWw","type":"arrayParam","arrayParam":{"params":[{"key":"smartTerminate","type":"bool","unit":"","desc":"5pm66IO95Y+W5raI5Yet5Y2V5Lu75YqhLCDkvJroh6rliqjlsIbljbjotKfnmoTotKfnianmlL7lm57lj5botKflj6M=","cloneEnable":false,"boolValue":false}]},"cloneEnable":false}]}]},{"ord":0,"name":"PathPlanning","desc":"6Lev5b6E6KeE5YiS","maxCount":1,"devices":[{"name":"PlanPlanning","desc":"6Lev5b6E6KeE5YiS","isDisplay":true,"isEnabled":true,"deviceParams":[{"key":"basic","desc":"5Z+656GA5Y+C5pWw","type":"arrayParam","arrayParam":{"params":[{"key":"angleFactor","type":"double","unit":"","desc":"6KeS5bqm57O75pWw","cloneEnable":false,"doubleValue":1,"doubleMaxvalue":10000,"doubleMinvalue":0},{"key":"curveFactor","type":"double","unit":"","desc":"5puy546H57O75pWw","cloneEnable":false,"doubleValue":0.01,"doubleMaxvalue":10000,"doubleMinvalue":0},{"key":"queueFactor","type":"double","unit":"","desc":"5o6S6Zif57O75pWw77yM6LaK5aSn5aaC5p6c5YmN5pa56L2m6LaK5aSa5Y+v6IO95Lya5o+Q5YmN57uV5byA","cloneEnable":false,"doubleValue":1,"doubleMaxvalue":10000,"doubleMinvalue":0},{"key":"slowDownFactor","type":"double","unit":"","desc":"5YeP6YCf57O75pWw77yM6LaK5aSn5aaC5p6c5YmN5pa56L2m5YeP6YCf5Y+v6IO95Lya5o+Q5YmN57uV5byA","cloneEnable":false,"doubleValue":1,"doubleMaxvalue":10000,"doubleMinvalue":0},{"key":"stopFactor","type":"double","unit":"","desc":"5YGc6L2m57O75pWw77yM6LaK5aSn5aaC5p6c5YmN5pa56L2m5YGc5LiL5p2l5Y+v6IO95Lya5o+Q5YmN57uV5byA","cloneEnable":false,"doubleValue":100,"doubleMaxvalue":10000,"doubleMinvalue":0}]},"cloneEnable":false}]}]},{"ord":0,"name":"charger","desc":"Y2hhcmdlcg==","maxCount":0,"devices":[{"name":"charger","desc":"Y2hhcmdlcg==","isDisplay":true,"isEnabled":false,"deviceParams":[{"key":"brand","desc":"YnJhbmQ=","type":"comboParam","comboParam":{"childKey":"src-800","childParams":[{"key":"src-800","desc":"c3JjLTgwMA==","params":[{"key":"ip","type":"ip","unit":"","desc":"c3JjIGNoYXJnZXIgc3BvdCBpcA==","cloneEnable":false,"stringValue":"192.168.1.1"}]}]},"cloneEnable":false}]}]},{"ord":0,"name":"proxy","desc":"cHJveHk=","maxCount":0,"devices":[{"name":"proxy","desc":"cHJveHk=","isDisplay":true,"isEnabled":true,"deviceParams":[{"key":"type","desc":"dHlwZQ==","type":"comboParam","comboParam":{"childKey":"modbusTcp","childParams":[{"key":"ModbusTCP","desc":"TW9kYnVzVENQ","params":[{"key":"ip","type":"string","unit":"","desc":"bW9kYnVzVGNwIGlw","cloneEnable":false,"stringValue":"127.0.0.1"},{"key":"port","type":"uint32","unit":"","desc":"bW9kYnVzVGNwIHBvcnQ=","cloneEnable":false,"uint32Value":503,"uint32Maxvalue":65535,"uint32Minvalue":1},{"key":"slaveId","type":"uint32","unit":"","desc":"bW9kYnVzVGNwIHNsYXZlSWQ=","cloneEnable":false,"uint32Value":1,"uint32Maxvalue":65535,"uint32Minvalue":1},{"key":"timeout","type":"uint32","unit":"","desc":"dGltZW91dCB0aW1l","cloneEnable":false,"uint32Value":120,"uint32Maxvalue":65535,"uint32Minvalue":1}]},{"key":"HTTP","desc":"SFRUUA==","params":[{"key":"baseurl","type":"string","unit":"","desc":"SFRUUCBiYXNlIHVybA==","cloneEnable":false,"stringValue":"http://example.com"}]},{"key":"Tcp","desc":"VGNw","params":[{"key":"ip","type":"string","unit":"","desc":"VGNwIGlw","cloneEnable":false,"stringValue":"127.0.0.1"},{"key":"port","type":"uint32","unit":"","desc":"VGNwIHBvcnQ=","cloneEnable":false,"uint32Value":504,"uint32Maxvalue":65535,"uint32Minvalue":1},{"key":"timeout","type":"uint32","unit":"","desc":"dGltZW91dCB0aW1l","cloneEnable":false,"uint32Value":120,"uint32Maxvalue":65535,"uint32Minvalue":1}]}]},"cloneEnable":false}]}]}]}
```

The JSON-formatted file is generated using Protobuf, which means that in the program, the model file exists in the form of a Protobuf structure. It is only exported as a JSON format when saved as a file. When users want to parse the model file themselves, they can either use Protobuf or simply use a JSON library to directly parse the model file. For specific information about JSON, please refer to the JSON website at http://www.json.org/json-zh.html, which also lists commonly used JSON libraries for various programming languages.

## Protobuf format of model file

Protobuf3: see Google official doc.

**message_model.proto**

```protobuf
syntax = "proto3";
package rbk.protocol.model;

message Message_Param {                                                                        // Parameters (Key-Value-Maximum-Minimum-Description-Unit)
        string key = 1;
        string type = 2;                                                                        // "bytes","string","ip"; "bool"; "int32","uint32","int64","uint64","float","double"
        oneof oneof_value {
                string string_value = 3;
                bool bool_value = 4;
                int32 int32_value = 5;
                uint32 uint32_value = 6;
                int64 int64_value = 7;
                uint64 uint64_value = 8;
                float float_value = 9;
                double double_value = 10;
                bytes bytes_value = 11;
        }
        oneof oneof_maxValue {
                int32 int32_maxvalue = 12;
                uint32 uint32_maxvalue = 13;
                int64 int64_maxvalue = 14;
                uint64 uint64_maxvalue = 15;
                float float_maxvalue = 16;
                double double_maxvalue = 17;

        }
        oneof oneof_minValue {
                int32 int32_minvalue = 18;
                uint32 uint32_minvalue = 19;
                int64 int64_minvalue = 20;
                uint64 uint64_minvalue = 21;
                float float_minvalue = 22;
                double double_minvalue = 23;
        }
        string unit = 24;                                                                        // unit：deg ,rad,m,cm,mm...
        string desc = 25;                                                                        // desc:(base64-for Chinese)

        bool clone_enable = 32;
}

message Message_ChildParam{                                                                // Select box single option
        string key = 1;                                                                                // key
        string desc = 2;                                                                        // desc (base64-for Chinese)
        repeated Message_Param params = 11;
}

message Message_ArrayParam{                                                                // Parameters List
        repeated Message_Param params = 1;                                        // A list of all parameters under this list.
}

message Message_ComboParam{                                                 // ComboBox
        string child_key = 3;                                      // The current default value of the drop-down box (the selected key in the drop-down list)
        repeated Message_ChildParam child_params = 11;          // drop-down list
}

message Message_DeviceParam {                                                        // device params
        string key = 1;                                                                                // key
        string desc = 2;
        string type = 3;                                                                        // parameter type (comboParam/arrayParam)
        oneof oneof_deviceValue {
                Message_ComboParam combo_param = 4;                                // Drop-down box data selection
                Message_ArrayParam array_param = 5;                                // List data
        }
        bool clone_enable = 32;
}

message Message_Device {                                                                // device
        string name = 1;                                               // name
        string desc        = 2;                                                       // description (base64-for Chinese)
        bool is_display = 3;                                    // Whether to display it to the interface in the form of graphics.
        bool is_enabled = 4;                                     //  Is the device activated for use
        repeated Message_DeviceParam device_params = 11;         // All parameters under this equipment
}

message Message_DeviceType {                                                        // device type
        uint32 ord = 1;                                                // Display order for interface layers
        string name = 2;                                               // name
        string desc        = 3;                                                               // description (base64-for Chinese)
        uint32 maxCount = 4;                                           // device max count (Default or =0 means unlimited)
        repeated Message_Device devices = 11;                   // All devices under this device type
}

message Message_Model {
        string model = 1;                                                                        //Model file name
        repeated Message_DeviceType device_types = 11;           // All equipment types
}
```

## JSON format of model file

JSON format of model file is converted from Protobuf format, and JSON and Protobuf formats can be converted to each other.

According to the rules of Protobuf3:
After changing from Protobuf to JSON, the key will change from underline separation to small hump form, such as device_types to deviceTypes.

## Declaration

Because the model file is a private format defined by our company, it may be changed in the future, and 100% backwards compatibility is not guaranteed.
