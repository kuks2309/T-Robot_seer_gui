# Upload robot script

> Source: https://seer-group.feishu.cn/wiki/AA3xwZC1uizkHokXcilcydsmntd (accessed 2026-07-10)
> Robokit API Protocol > TCP/IP API > Robot Configuration API

## Request

- **Number**: 4021 (0x0FB5)
- **Name**: robot_config_uploadscript_req
- **Description**: Upload robot script
- **JSON Data Area**: See the table below

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| type | string | The type of robot script, "module" = institutional script, "genetic" = generic script | No |
| relative_path | string | Relative directory of the script, the same as in Script Query | No |
| script | string | python script string | No |

### Request Example

```json
{
  "type": "module",
  "relative_path": "helloWorld/template.py",
  "script": "# -*- coding: utf-8 -*-\n# @Date: 2023/01/01\n# @Author: zhong\n# @File: template.py\n# @Version: 1.0\n# @Project: Example of Institutional Script Template\n# @Coding:\n# @Update:\n\nimport json\nimport time\n\nfrom rbkSim import SimModule\nfrom rbk import MoveStatus, BasicModule, ParamServer\nfrom robot import ModuleTool, MotorType, Motor, Robot\n\n# =======Script input parameters=======\n\"\"\"\n####BEGIN DEFAULT ARGS####\n{\n \"operation\": {\n \"value\": \"opt1\",\n \"default_value\":[\"opt1\", \"opt2\", \"opt3\", \"clear\", \"show\"],\n \"type\": \"complex\" \n },\n \"param1\":{\n \"value\": 0,\n \"type\": \"int\"\n }, \n \"param2\": {\n \"value\": 0.0,\n \"type\": \"float\"\n },\n \"param3\":{\n \"value\": \"\",\n \"tips\": \"json format parameter\",\n \"type\": \"json\"\n }\n}\n####END DEFAULT ARGS####\n\"\"\"\n\n\nclass Module(BasicModule):\n def __init__(self, r: SimModule, args):\n super(Module, self).__init__()\n p = ParamServer(__file__)\n self.timeout = p.loadParam(\"timeout\", type=\"int\", default=120, maxValue=300, minValue=0, unit=\"s\",\n comment=\" Run timeout\")\n self.init = True\n self.status = MoveStatus.NONE\n self.report_info = dict()\n self.motor1 = Motor(r, MotorType.LINEAR_MOTOR, \"lift\", -1)\n self.robot = Robot(r)\n self.opt = args.get(\"operation\", None)\n self.param1 = args.get(\"param1\", None)\n self.param2 = args.get(\"param2\", None)\n self.param3 = args.get(\"param3\", None)\n r.logInfo(f\"init args: {args}\")\n\n def run(self, r: SimModule, args):\n self.status = MoveStatus.RUNNING\n if self.init:\n self.init = False\n # =====Parameter initialization and parameter checking=====\n pass\n # Timeout judgment\n if time.time() - self.start_time > self.timeout:\n r.setError(f\"script running timeout\")\n\n # =====Processing business logic=====\n r.setNotice(f\"param2: {self.param2}\")\n if self.param2 is not None:\n ret = self.robot.lift(self.motor1, self.param2)\n if ret:\n self.status = MoveStatus.FINISHED\n\n # Lower generator speed\n r.publishSpeed()\n # Printing motor operation data\n self.report_info['motor_info'] = self.robot.state\n\n # =====Error reporting and clearing=====\n if args.get(\"operation\", None) == \"clear\":\n self.clear(r)\n if args.get(\"operation\", None) == \"show\":\n self.show(r)\n\n # =====Data reporting and log printing=====\n self.report_info['args'] = args\n self.report_info['task_status'] = self.status\n\n r.setInfo(json.dumps(self.report_info))\n r.logInfo(json.dumps(self.report_info))\n return self.status\n\n def cancel(self, r: SimModule):\n # =====Business when processing task cancellation=====\n r.setNotice(f\"cancel task\")\n self.status = MoveStatus.NONE\n\n def suspend(self, r: SimModule):\n # =====Business when processing task suspension=====\n r.setNotice(f\"suspend task\")\n self.status = MoveStatus.SUSPENDED\n\n def clear(self, r: SimModule):\n r.clearNotice(57300)\n r.clearWarning(55300)\n r.clearError(53000)\n # Delayed processing\n if ModuleTool.delay(0.5):\n self.status = MoveStatus.FINISHED\n\n def show(self, r: SimModule):\n r.setError(\"show error\")\n r.setWarning(\"show warning\")\n r.setNotice(\"show notice\")\n self.status = MoveStatus.FINISHED\n\n\nif __name__ == '__main__': # Local run test\n r1 = SimModule()\n args1 = {}\n m = Module(r1, args1)\n run_counter = 0\n while m.status is not MoveStatus.FAILED and m.status is not MoveStatus.FINISHED:\n m.run(r1, args1)\n if run_counter > 10:\n break\n else:\n run_counter += 1"
}
```

## Response

- **Number**: 14021 (0x36C5)
- **Name**: robot_config_uploadscript_res
- **Description**: Response to uploading robot script
- **JSON Data Area**: See below

| Field Name | Type | Description | can be defaulted |
|---|---|---|---|
| ret_code | number | API Error Code | Yes |
| create_on | string | API Upload Timestamp | Yes |
| err_msg | string | Error Message | Yes |

### Response Example

```json
{
  "create_on": "2024-05-07T11:53:44.100+0800",
  "ret_code": 0
}
```
