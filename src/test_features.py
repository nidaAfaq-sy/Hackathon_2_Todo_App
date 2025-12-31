"""
Manual test script to verify all Phase I features
Tests each feature according to specifications
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from storage.task_storage import TaskStorage
from services.todo_service import TodoService


def test_add_task():
    """Test add task feature (phase-1.add-task.md)"""
    print("\n=== Testing Add Task Feature ===")
    storage = TaskStorage()
    service = TodoService(storage)

    # Test 1: Add valid task
    success, message, task = service.add_task("Buy groceries", "Milk, bread, eggs")
    print(f"Test 1 - Add valid task: {'PASS' if success else 'FAIL'}")
    print(message)

    # Test 2: Add task without description
    success, message, task = service.add_task("Complete homework")
    print(f"\nTest 2 - Add task without description: {'PASS' if success else 'FAIL'}")
    print(message)

    # Test 3: Empty title (should fail)
    success, message, task = service.add_task("")
    print(f"\nTest 3 - Empty title (should fail): {'PASS' if not success else 'FAIL'}")
    print(message)

    # Test 4: Only spaces title (should fail)
    success, message, task = service.add_task("   ")
    print(f"\nTest 4 - Only spaces title (should fail): {'PASS' if not success else 'FAIL'}")
    print(message)


def test_view_tasks():
    """Test view tasks feature (phase-1.view-task.md)"""
    print("\n\n=== Testing View Tasks Feature ===")
    storage = TaskStorage()
    service = TodoService(storage)

    # Test 1: View when no tasks exist
    message = service.view_all_tasks()
    print("Test 1 - View empty list:")
    print(message)

    # Add some tasks
    _, _, task1 = service.add_task("Task 1", "First task")
    _, _, task2 = service.add_task("Task 2", "Second task")
    _, _, task3 = service.add_task("Task 3", "Third task")

    # Test 2: View all tasks
    print("\nTest 2 - View all tasks:")
    message = service.view_all_tasks()
    print(message)

    # Test 3: View specific task
    success, message = service.view_task(task1.id)
    print(f"\nTest 3 - View task ID {task1.id}: {'PASS' if success else 'FAIL'}")
    print(message)

    # Test 4: View non-existent task
    success, message = service.view_task(999)
    print(f"\nTest 4 - View non-existent task (should fail): {'PASS' if not success else 'FAIL'}")
    print(message)


def test_update_task():
    """Test update task feature (phase-1.update-task.md)"""
    print("\n\n=== Testing Update Task Feature ===")
    storage = TaskStorage()
    service = TodoService(storage)

    _, _, task = service.add_task("Original Title", "Original Description")

    # Test 1: Update title only
    success, message = service.update_task(task.id, new_title="Updated Title")
    print(f"Test 1 - Update title only: {'PASS' if success else 'FAIL'}")
    print(message)

    # Test 2: Update description only
    success, message = service.update_task(task.id, new_description="Updated Description")
    print(f"\nTest 2 - Update description only: {'PASS' if success else 'FAIL'}")
    print(message)

    # Test 3: Update both
    success, message = service.update_task(task.id, "Final Title", "Final Description")
    print(f"\nTest 3 - Update both: {'PASS' if success else 'FAIL'}")
    print(message)

    # Test 4: Update non-existent task
    success, message = service.update_task(999, "New Title")
    print(f"\nTest 4 - Update non-existent task (should fail): {'PASS' if not success else 'FAIL'}")
    print(message)

    # Test 5: Empty title (should fail)
    success, message = service.update_task(task.id, new_title="")
    print(f"\nTest 5 - Empty title (should fail): {'PASS' if not success else 'FAIL'}")
    print(message)


def test_delete_task():
    """Test delete task feature (phase-1.delete-task.md)"""
    print("\n\n=== Testing Delete Task Feature ===")
    storage = TaskStorage()
    service = TodoService(storage)

    _, _, task1 = service.add_task("Task to delete", "This will be deleted")
    _, _, task2 = service.add_task("Task to keep", "This will stay")

    print("Before deletion:")
    print(service.view_all_tasks())

    # Test 1: Delete existing task
    success, message, deleted_task = service.delete_task(task1.id)
    print(f"\nTest 1 - Delete existing task: {'PASS' if success else 'FAIL'}")
    print(message)

    print("\nAfter deletion:")
    print(service.view_all_tasks())

    # Test 2: Delete non-existent task
    success, message, deleted_task = service.delete_task(999)
    print(f"\nTest 2 - Delete non-existent task (should fail): {'PASS' if not success else 'FAIL'}")
    print(message)


def test_mark_complete():
    """Test mark complete/incomplete feature (phase-1.mark-complete.md)"""
    print("\n\n=== Testing Mark Complete/Incomplete Feature ===")
    storage = TaskStorage()
    service = TodoService(storage)

    _, _, task = service.add_task("Task to toggle", "Testing completion toggle")

    # Test 1: Mark incomplete task as complete
    success, message = service.toggle_task_completion(task.id)
    print(f"Test 1 - Mark as complete: {'PASS' if success else 'FAIL'}")
    print(message)

    # Test 2: Mark complete task as incomplete
    success, message = service.toggle_task_completion(task.id)
    print(f"\nTest 2 - Mark as incomplete: {'PASS' if success else 'FAIL'}")
    print(message)

    # Test 3: Toggle multiple times
    service.toggle_task_completion(task.id)
    success, message = service.toggle_task_completion(task.id)
    print(f"\nTest 3 - Toggle multiple times: {'PASS' if success else 'FAIL'}")
    print(message)

    # Test 4: Toggle non-existent task
    success, message = service.toggle_task_completion(999)
    print(f"\nTest 4 - Toggle non-existent task (should fail): {'PASS' if not success else 'FAIL'}")
    print(message)


def test_integration():
    """Integration test - full workflow"""
    print("\n\n=== Integration Test - Full Workflow ===")
    storage = TaskStorage()
    service = TodoService(storage)

    print("1. Adding tasks...")
    _, _, task1 = service.add_task("Learn Python", "Complete tutorial")
    _, _, task2 = service.add_task("Build todo app", "Spec-driven development")
    _, _, task3 = service.add_task("Write tests", "Test all features")

    print("\n2. Viewing all tasks:")
    print(service.view_all_tasks())

    print(f"\n3. Completing task {task2.id}...")
    success, message = service.toggle_task_completion(task2.id)
    print(message)

    print("\n4. Viewing updated list:")
    print(service.view_all_tasks())

    print(f"\n5. Updating task {task1.id}...")
    success, message = service.update_task(task1.id, new_description="Complete Python 3.13 tutorial")
    print(message)

    print(f"\n6. Viewing task {task1.id} details:")
    success, message = service.view_task(task1.id)
    print(message)

    print(f"\n7. Deleting task {task3.id}...")
    success, message, _ = service.delete_task(task3.id)
    print(message)

    print("\n8. Final task list:")
    print(service.view_all_tasks())

    print("\nIntegration test completed successfully!")


if __name__ == "__main__":
    print("="*60)
    print("TODO APP - PHASE I FEATURE TESTS")
    print("Testing all features according to specifications")
    print("="*60)

    test_add_task()
    test_view_tasks()
    test_update_task()
    test_delete_task()
    test_mark_complete()
    test_integration()

    print("\n" + "="*60)
    print("ALL TESTS COMPLETED")
    print("="*60)
