# Phase I – Todo Core Specification

## Overview
Ye document Todo application ke core rules aur structure define karta hai.
Is phase mein app sirf console based hogi aur data memory mein store hoga.

## Task Entity
Har Task ke paas ye fields hon gi:

- id: integer
  - unique hoga
  - automatically generate hoga

- title: string
  - required hoga
  - empty ya sirf spaces allow nahi hon gi

- description: string
  - optional hoga

- completed: boolean
  - default value false hogi

## Task Creation Rules
- Naya task hamesha incomplete hoga
- Title mandatory hoga
- Description optional hogi

## Task Update Rules
- User title aur description update kar sakta hai
- Task ID change nahi ho sakti

## Task Completion Rules
- Task ko complete ya incomplete mark kiya ja sakta hai
- Completion sirf boolean toggle hoga

## Task Deletion Rules
- Task sirf valid ID se delete hoga
- Agar ID galat ho to error message dikhaya jaye

## Storage Rules
- Tasks sirf memory mein store hon gi
- Program band hone par data delete ho jayega
- Koi database ya file use nahi hogi

## Error Handling
- Invalid ID par user-friendly message dikhaya jaye
- Empty title par task create na ho

## CLI Behavior
- User ko clear menu options dikhaye jayen
- Har action ke baad proper feedback mile
