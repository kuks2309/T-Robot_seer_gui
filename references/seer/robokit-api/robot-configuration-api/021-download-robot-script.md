# Download Robot Script

> Source: https://seer-group.feishu.cn/wiki/MnI4wv5p6i8z3fkhs4zc4AeKnPg (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

## Request

- **Code**: 4022 (0x0FB6)
- **Name**: robot_config_downloadscript_req
- **Description**: Download robot script
- **JSON Data Area**: See the table below

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| type | string | The type of robot script, "module" = institutional script, "genetic" = generic script | No |
| relative_path | string | Relative directory of the script, the same as in Script Query | No |

### Request Example

The following represents downloading the robot mechanism script syspy/addMoveTaskList.py

```json
{
        "type": "module",
        "relative_path": "syspy/addMoveTaskList.py"
}
```

## Response

- **Number**: 14022 (0x36C6)
- **Name**: robot_config_downloadscript_res
- **Description**: Response for downloading robot scripts
- **JSON Data Area**: See below

### Response Example

```python
import json
import time
from rbk import MoveStatus, BasicModule, ParamServer
from rbkSim import SimModule
"""
####BEGIN DEFAULT ARGS####
{
    "move_task_list": {
        "value": "",
        "tips": "task",
        "unit": "",
        "type": "json"
    }
}
####END DEFAULT ARGS####
"""

"""
####BEGIN DESCRIPTION####
this is the description for this script
####END DESCRIPTION####
"""
class Module(BasicModule):
    """Let the music play, it will only play once by default
    """
    def __init__(self, r:SimModule, args):
        super(Module, self).__init__()
        self.init = True    
        self.status = MoveStatus.NONE
        self.task = ""
    def run(self, r:SimModule,args):
        """ Main function, the run function will be executed every run cycle.

        Args:
            r (SimModule): a class of MoveFactory, which includes basic functions such as motor control, status query, and message query
            args ([type]): input parameter, a json class

        Returns:
            [type]: Return the running status, MoveStatus, used to indicate the running status of the script
        """
        if self.status == MoveStatus.FINISHED:
            return self.status
        self.status = MoveStatus.RUNNING
        if self.init:
            self.task = args.get("move_task_list","")
            self.init = False
        r.logInfo(str(type(self.task)))
        if type(self.task) == str:
            r.addMoveTaskList(str(self.task))
        elif type(self.task) == dict or type(self.task) == list:
            r.addMoveTaskList(json.dumps(self.task))
        else:
            r.setError('args error {}'.format(json.dumps(args)))
        self.status = MoveStatus.FINISHED
        return self.status

if __name__ == '__main__':
    import rbkSim
    r = rbkSim.SimModule()
    m = Module(r,None)
    data = {"move_task_list":[{"id":"LM1","source_id":"LM2","task_id":"1"}]}
    print(m.run(r, data))
```
