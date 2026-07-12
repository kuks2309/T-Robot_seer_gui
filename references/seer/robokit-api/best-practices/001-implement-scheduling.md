# Implement Scheduling

> Source: https://seer-group.feishu.cn/wiki/M0YdwXIXUizjGakNgCWcXoBJnaf (accessed 2026-07-10)
> Robokit API Protocol > Best Practices

## 1. Channel

This agreement involves two types of communication channels.

### 1.1 Request response channel

The robot acts as a TCP server level, and the scheduler acts as a TCP client. The scheduler sends tasks serially, and the robot responds. Serial means that the scheduler will not send the next task until it sends and receives a response.

### 1.2 Robot data reporting channel

The robot acts as a TCP server level, and the scheduler acts as a TCP client. When the scheduler connects to the robot through this channel, the robot actively pushes the robot's data and status to the scheduler at the specified frequency.

## 2. Communications Protocol

### 2.1 Issue navigation tasks to robots

Port: 19206. This port belongs to the request response channel.

API Number: 3066

### 2.2 Check the status of navigation tasks

Port: 19204. This port belongs to the request response channel.

Request number: 1110

### 2.3 Control

Obtain and release control of the robot on port 19207, which belongs to the request-response channel.

Gain control

- Request number: 4005

Release control

- Request number: 4006

Query robot control, at port: 19204, which belongs to the request response channel.

- Request number: 1060

### 2.4 The robot actively uploads data while running

Port: 19301, which belongs to the active reporting channel.

When the scheduling connection robot is connected to this port, the port will automatically upload data and status of the robot during operation.

Response Number: 19301

### 2.5 Configure the frequency and content of data actively reported by the robot

Port: 19207, which belongs to the request response channel.

Regarding Section 2.4, the list of fields reported by the robot excludes the fields in the list if the request contains excluded_fields; otherwise, only these fields are reported if the request contains included_fields; otherwise, the default fields are reported.

On port 19301, the default frequency for reporting is 10Hz, which means reporting once every 100ms.

> Note: include_fields and exclude_fields cannot be set at the same time.

Set the current connection

- Request number: 9300

Set global

- Request number: 4091

> Pay attention to the priority for the current connection: set the current connection > set global

### 2.6 Suspension and continuation

Port: 19206, which belongs to the request response channel.

Use "Pause (3001)" and "Continue (3002)" to control the robot to pause and continue the task.

### 2.7 Clear errors

Port: 19207, which belongs to the request response channel.

Request number: 4009

Using this port, all current error states of the robot can be cleared. Note that errors or faults that have not actually been recovered will reappear after clearing.

### 2.8 Cancel tasks

Port: 19206, which belongs to the request response channel.

Request number: 3067

Cancel the currently executing task and subsequent tasks that "have been issued but the robot has not yet executed".

## 3. Communication logic

### 3.1 Regular task flow

Under the normal process, the robot meets the following conditions, and the scheduling can issue the task of "path navigation":

1. Network connection is normal
2. Have control over the robot
3. Status reporting is normal (not offline).
4. No emergencies, fatals, errors in status
5. The robot has no error codes 54004, 54025, 54013.
6. For forklifts, fork_auto_flag is true
7. The position of the robot is controllable, either on the corresponding path of the task (including at the endpoint of the path, or on the path), or on the path of the previous unfinished task.

In a "path navigation" request, multiple tasks can be included, that is, batch sending tasks. Its characteristics include:

1. Each task in the task array has task_id. The task_id of the task is unique in the universe.
2. A group of tasks sent in batches should be continuous, and the target point of each task is the starting point of the next task. The starting point and target point of each task have a direct path connection (except when the target point is the current position of the robot).
3. The robot will execute tasks in the order they are assigned. The robot will not fail the second task in the task array while the third task succeeds. If the Nth task fails, the subsequent tasks will be automatically cancelled by the robot at the current moment.
4. For a group of tasks sent in batches, the scheduler can query the status of each task in the order in which it was sent. The scheduler can also query the status of tasks through the task_status_package object provided in the RBK 19301 port.

The fields that must be included in the scheduling request to the robot are:

1. "task_id", string, the unique universe identifier of the task;
2. "Id", string, target site name, when the target location is not a site, but the current position of the robot (i.e., when stationary), its value is fixed to "SELF_POSITION";
3. "source_id", string, starting site name, when the starting position is not on a site, but the current position of the robot, its value is fixed to "SELF_POSITION".
4. The "operation" field must be a valid value if it appears, otherwise it will not be allowed to appear.

### 3.2 Exception handling

#### 3.2.1 Resend

1. The concept of "resend" refers to scheduling tasks that have already been sent, using the original "task_id" to send them again. When rbk receives a task that already exists "task_id", and the task has been completed or is running, or is suspended, or is waiting to be executed, it will not repeat the processing.
2. The scheduler can resend the task only if the task's status is "NotFound" (404) and the robot satisfies the 3.1 condition. The scheduler resends this and subsequent tasks as task_id.
3. Resend the task is to deal with "continuous query timeout" caused by network exceptions, or "task data loss after robot rbk shuts down and restarts in place".

#### 3.2.2 Task failed or cancelled

1. In rbk, if a task fails or is canceled, then at this moment, the subsequent tasks in the rbk task queue should be canceled.
2. For a given task_id task, complete, fail, cancel are final states, and once a task reaches a final state, its state can never be changed.
3. When encountering a failed or cancelled task, it enters the exception handling logic at the scheduling level. For example:
   1. Under certain conditions (such as task failure caused by sudden stop), after the error recovery, the robot can continue to perform, and it is necessary to send this task and subsequent tasks with a new task_id.
   2. If the scheduler believes that, under certain conditions, the robot should go to perform other business, then send new tasks to the robot.
   3. If the parsing of the issued task fails (such as formatting issues with the task, points not in the issued map), the task_id of this task and the task_id of subsequent tasks will not be stored in the queue of task history status.
4. If the rbk task fails and remains in the Error state, then the next dispatched tasks will become cancelled. Until the Error is cleared.
5. When it is determined that the robot has cleared errors or faults, but the robot still displays an error code, you can use the "Clear Errors" API described in Section 2.9 to clear the BigInt of the robot. Then send the task to the robot.

### 3.3 Logic of Control

Control logic of robots:

1. When one party obtains control, that is, exclusive control of the robot, the other parties have no right to control (but can check the status of the robot).
2. When one party obtains control, the other party can call the API that obtains control and seize control.
3. When one party gains control, only the controlling party itself can release control (other parties cannot release it on its behalf, but can preempt it).
4. When the robot is not exclusively controlled by either party, it can be controlled by either party. Note that this may create control conflicts.

For scheduling, if you need to control a robot, you need to first seize control of the robot. It is recommended that:

1. When the robot is uncontrolled, the dispatcher can seize control of it manually or automatically.
2. When a robot is under human control, the dispatcher can seize its control through manual confirmation.
