# Phase I – Mark Complete/Incomplete Feature Specification

## Feature Overview
User task ko complete ya incomplete mark kar sakta hai.

## Input Requirements
- Task ID (required):
  - Valid existing task ID honi chahiye
  - Integer format mein

## Process Flow
1. User se task ID input liya jaye
2. Task ID validate kiya jaye
3. Task ki current status check ki jaye
4. Status toggle ki jaye:
   - Agar incomplete hai to complete kar do
   - Agar complete hai to incomplete kar do
5. Success message dikhaya jaye with new status

## Validation Rules
- Invalid task ID par error:
  "Error: Task with ID [X] not found"
- Non-numeric input par error:
  "Error: Invalid ID format"

## Success Output for Marking Complete
```
Task marked as complete!
ID: [task id]
Title: [task title]
Status: Completed
```

## Success Output for Marking Incomplete
```
Task marked as incomplete!
ID: [task id]
Title: [task title]
Status: Incomplete
```

## Toggle Behavior
- Ye feature smart toggle hai
- User ko specify nahi karna "complete" ya "incomplete"
- System automatically opposite state apply karega
- Agar task pehle se complete hai to incomplete ho jayega
- Agar task incomplete hai to complete ho jayega

## Edge Cases
- Multiple times toggle kiya ja sakta hai
- Task ki title ya description is action se change nahi hogi
- Sirf completed boolean field toggle hoga
