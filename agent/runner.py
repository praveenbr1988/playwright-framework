# ============================================================
# agent/runner.py — Agent Runner (main entry point)
# ============================================================
# This is the script you run to kick off the whole pipeline:
#
#   python3 agent/runner.py
#
# It will:
#   1. Ask Claude to generate test cases
#   2. Save them to tests/test_ai_generated.py
#   3. Run all tests (including AI-generated ones)
#   4. Generate an HTML report
#   5. If any tests fail, ask Claude to fix them
# ============================================================

import subprocess
import sys
import os
from test_generator import TestAgent


def run_tests(test_file: str = None) -> tuple[int, str]:
    """
    Run pytest and capture the output.

    Returns:
        (return_code, output) — 0 means all passed, 1 means failures
    """
    cmd = ["python3", "-m", "pytest", "-v", "--html=reports/report.html", "--self-contained-html"]

    if test_file:
        cmd.append(test_file)

    print(f"\n🚀 Running: {' '.join(cmd)}")

    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        cwd=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # project root
    )

    return result.returncode, result.stdout + result.stderr


def main():
    print("=" * 60)
    print("🤖 PLAYWRIGHT AI TEST AGENT")
    print("=" * 60)

    agent = TestAgent()

    # ----------------------------------------------------------
    # STEP 1: Generate test cases with Claude AI
    # ----------------------------------------------------------
    print("\n📋 STEP 1: Generating test cases with Claude AI...")
    test_code, test_data = agent.analyse_and_generate()

    # ----------------------------------------------------------
    # STEP 2: Run the AI-generated tests
    # ----------------------------------------------------------
    print("\n🧪 STEP 2: Running AI-generated tests...")
    return_code, output = run_tests("tests/test_ai_generated.py")

    print(output)

    # ----------------------------------------------------------
    # STEP 3: If tests failed, ask Claude to fix them
    # ----------------------------------------------------------
    if return_code != 0:
        print("\n🔧 STEP 3: Tests failed! Asking Claude to fix them...")

        fix = agent.fix_failing_test(test_code, output)
        print("\n" + "=" * 60)
        print("🤖 CLAUDE'S DIAGNOSIS & FIX:")
        print("=" * 60)
        print(fix)

        # Extract fixed code and save it
        if "FIXED_CODE:" in fix:
            fixed_code = fix.split("FIXED_CODE:")[1].strip()
            # Strip markdown fences if present
            if fixed_code.startswith("```python"):
                fixed_code = fixed_code.split("```python")[1]
            if fixed_code.startswith("```"):
                fixed_code = fixed_code.split("```")[1]
            fixed_code = fixed_code.split("```")[0].strip()
            with open("../tests/test_ai_generated.py", "w") as f:
                f.write(fixed_code)
            print("\n✅ Fixed code saved! Re-running tests...")

            return_code, output = run_tests("tests/test_ai_generated.py")
            print(output)
    else:
        print("\n✅ STEP 3: All tests passed — no fixes needed!")

    # ----------------------------------------------------------
    # STEP 4: Run full test suite with HTML report
    # ----------------------------------------------------------
    print("\n📊 STEP 4: Running full test suite with HTML report...")
    run_tests()

    print("\n" + "=" * 60)
    print("✅ DONE! Open reports/report.html to see your full report")
    print("=" * 60)


if __name__ == "__main__":
    main()
