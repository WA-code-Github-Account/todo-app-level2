#!/usr/bin/env python3
"""Integration test script for the Todo CLI application.

This script manually verifies all CLI features work correctly.
Run with: python test_integration.py
"""

import subprocess
import sys


def run_command(cmd: str) -> tuple[int, str, str]:
    """Run a CLI command and return exit code, stdout, stderr."""
    result = subprocess.run(
        cmd,
        shell=True,
        capture_output=True,
        text=True,
    )
    return result.returncode, result.stdout, result.stderr


def test(name: str, cmd: str, expected_in_output: str | None = None, expect_error: bool = False) -> bool:
    """Run a test and print result."""
    print(f"\n{'='*60}")
    print(f"TEST: {name}")
    print(f"CMD:  {cmd}")
    print("-" * 60)

    exit_code, stdout, stderr = run_command(cmd)
    output = stdout + stderr

    print(f"OUTPUT:\n{output}")
    print(f"EXIT CODE: {exit_code}")

    passed = True

    if expect_error and exit_code == 0:
        print("FAIL: Expected error but got success")
        passed = False
    elif not expect_error and exit_code != 0:
        print(f"FAIL: Expected success but got exit code {exit_code}")
        passed = False

    if expected_in_output and expected_in_output not in output:
        print(f"FAIL: Expected '{expected_in_output}' in output")
        passed = False

    if passed:
        print("✓ PASS")
    else:
        print("✗ FAIL")

    return passed


def main() -> int:
    """Run all integration tests."""
    print("=" * 60)
    print("TODO CLI INTEGRATION TESTS")
    print("=" * 60)

    results: list[bool] = []

    # Test 1: Help command
    results.append(test(
        "Help command",
        "python -m todo.main --help",
        "Manage your tasks"
    ))

    # Test 2: Version command
    results.append(test(
        "Version command",
        "python -m todo.main --version",
        "0.1.0"
    ))

    # Test 3: List empty
    results.append(test(
        "List empty todo list",
        "python -m todo.main list",
        "No tasks found"
    ))

    # Test 4: Add task with title only
    results.append(test(
        "Add task with title",
        'python -m todo.main add "Buy groceries"',
        "Task added successfully"
    ))

    # Test 5: Add task with description
    results.append(test(
        "Add task with description",
        'python -m todo.main add "Complete report" -d "Q4 financial report"',
        "Task added successfully"
    ))

    # Test 6: List all tasks
    results.append(test(
        "List all tasks",
        "python -m todo.main list",
        "Buy groceries"
    ))

    # Test 7: List incomplete tasks
    results.append(test(
        "List incomplete tasks",
        "python -m todo.main list -s incomplete",
        "incomplete"
    ))

    # Test 8: Add empty title (should fail)
    results.append(test(
        "Reject empty title",
        'python -m todo.main add ""',
        "cannot be empty",
        expect_error=True
    ))

    # Test 9: Update non-existent task
    results.append(test(
        "Update non-existent task",
        'python -m todo.main update task_invalid -t "New title"',
        "not found",
        expect_error=True
    ))

    # Test 10: Toggle non-existent task
    results.append(test(
        "Toggle non-existent task",
        "python -m todo.main toggle task_invalid",
        "not found",
        expect_error=True
    ))

    # Test 11: Delete non-existent task
    results.append(test(
        "Delete non-existent task",
        "python -m todo.main delete task_invalid -f",
        "not found",
        expect_error=True
    ))

    # Test 12: Invalid status filter
    results.append(test(
        "Invalid status filter",
        "python -m todo.main list -s invalid",
        "Invalid status filter",
        expect_error=True
    ))

    # Summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)

    passed = sum(results)
    total = len(results)

    print(f"\nPassed: {passed}/{total}")

    if passed == total:
        print("\n✓ ALL TESTS PASSED!")
        return 0
    else:
        print(f"\n✗ {total - passed} TEST(S) FAILED")
        return 1


if __name__ == "__main__":
    # Change to src directory for proper imports
    import os
    os.chdir(os.path.join(os.path.dirname(__file__), "src"))
    sys.exit(main())
