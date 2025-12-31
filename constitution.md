# Todo App Constitution – Phase I

## Purpose
Is project ka maqsad Spec-Driven Development seekhna hai.
Saara code AI (Claude Code) likhega. Human manually code nahi likhega.

## Core Rules
1. Code manually likhna mana hai.
2. Har feature pehle spec se define hoga.
3. Agar output galat ho, spec change hogi, code nahi.
4. Sirf Phase I ke features allow hain.

## Technology Rules
- Language: Python 3.13+
- Console based application
- In-memory data (database ya file save nahi hogi)
- Sirf Python standard library use hogi

## Architecture Rules
- Code clean aur readable hoga
- Alag files for:
  - models (Task)
  - services (business logic)
  - storage (in-memory list)
  - CLI (user input/output)

## Todo Rules
- Har task ka unique ID hoga
- Task ke fields:
  - id
  - title
  - description (optional)
  - completed (true/false)
- Task default incomplete hoga

## Error Handling
- Galat ID par proper message dikhaya jaye
- Empty title allow nahi hoga

## AI Collaboration Rules
- Claude Code sirf specs follow karega
- Constitution aur specs highest authority hain
