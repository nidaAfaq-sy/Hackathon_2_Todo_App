# Phase I – View Task Feature Specification

## Feature Overview
User apne saare tasks dekh sakta hai ya specific task ki details dekh sakta hai.

## View All Tasks
### Display Format
Agar tasks hain:
```
=== All Tasks ===
1. [ID: 1] [✓] Task title (Completed)
2. [ID: 2] [ ] Task title (Incomplete)
```

Agar koi task nahi hai:
```
No tasks found. Add a task to get started!
```

### Display Rules
- Tasks ID ke order mein display hon
- Completed tasks ke saath [✓] symbol
- Incomplete tasks ke saath [ ] symbol
- Har task ke saath completion status (Completed/Incomplete)

## View Single Task
### Input
- Task ID (integer)

### Display Format
```
=== Task Details ===
ID: 1
Title: Task title here
Description: Task description here
Status: Completed/Incomplete
```

### Error Cases
- Invalid ID par message:
  "Error: Task with ID [X] not found"
- Non-numeric input par message:
  "Error: Invalid ID format"

## Sorting
- Tasks default ID ke ascending order mein display hon
- Koi special sorting nahi chahiye Phase I mein
