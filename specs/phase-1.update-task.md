# Phase I – Update Task Feature Specification

## Feature Overview
User existing task ki title aur description update kar sakta hai.

## Input Requirements
- Task ID (required):
  - Valid existing task ID honi chahiye
  - Integer format mein

- New Title (optional):
  - Agar empty string di jaye to title change na ho
  - Agar value di jaye to validate kiya jaye
  - Sirf spaces allow nahi

- New Description (optional):
  - Agar empty string di jaye to description clear ho jaye
  - User description update na karna chahe to skip kar sakta hai

## Process Flow
1. User se task ID input liya jaye
2. Task ID validate kiya jaye (exists or not)
3. User se poocha jaye kya update karna hai:
   - Update title? (y/n)
   - Update description? (y/n)
4. User ki choice ke mutabiq input liya jaye
5. Changes apply kiye jayen
6. Success message dikhaya jaye

## Validation Rules
- Invalid task ID par error:
  "Error: Task with ID [X] not found"
- Empty title par error:
  "Error: Title cannot be empty"
- Title mein sirf spaces par error:
  "Error: Title cannot be empty"

## Success Output
```
Task updated successfully:
ID: [task id]
Title: [new title]
Description: [new description]
Status: [current status]
```

## Edge Cases
- Agar user title aur description dono update na kare to message:
  "No changes made"
- Task ki completion status update feature se change nahi hogi
- Leading/trailing spaces trim ho jayen
