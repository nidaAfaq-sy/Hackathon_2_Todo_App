# Phase I – Delete Task Feature Specification

## Feature Overview
User apne tasks ko delete kar sakta hai using task ID.

## Input Requirements
- Task ID (required):
  - Valid existing task ID honi chahiye
  - Integer format mein

## Process Flow
1. User se task ID input liya jaye
2. Task ID validate kiya jaye
3. Confirmation poocha jaye:
   "Are you sure you want to delete this task? (y/n)"
4. Agar yes (y) to task delete ho jaye
5. Agar no (n) to operation cancel ho jaye
6. Appropriate message dikhaya jaye

## Validation Rules
- Invalid task ID par error:
  "Error: Task with ID [X] not found"
- Non-numeric input par error:
  "Error: Invalid ID format"

## Success Output
```
Task deleted successfully!
Deleted task:
ID: [task id]
Title: [task title]
```

## Cancellation Output
```
Deletion cancelled.
```

## Edge Cases
- Delete hone ke baad baki tasks ki IDs change nahi hon gi
- Deleted task recover nahi ho sakta (Phase I mein undo nahi hai)
- Confirmation case-insensitive ho (Y, y, N, n sab accept hon)

## Security Note
- Accidental deletion rokne ke liye confirmation required hai
