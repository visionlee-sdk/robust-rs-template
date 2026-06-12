#!/usr/bin/env python3
import os
import subprocess
import sys
from pathlib import Path

def run(cmd, extra_env=None):
    env = os.environ.copy()
    if extra_env:
        env.update(extra_env)
    print("+", " ".join(cmd))
    subprocess.run(cmd, check=True, env=env)

def main():
    if len(sys.argv) < 2:
        print("usage: dev.py [test|nextest|cov|mutants]")
        sys.exit(1)

    cmd = sys.argv[1]

    if cmd == "test":
        run(["cargo", "test", "--workspace", "--all-features"])
    elif cmd == "nextest":
        run(
            ["cargo", "nextest", "run", "--workspace", "--all-features"],
            {"NEXTEST_TEST_THREADS": os.environ.get("NEXTEST_TEST_THREADS", "num-cpus")},
        )
    elif cmd == "cov":
        Path("target/llvm-cov").mkdir(parents=True, exist_ok=True)
        run(
            [
                "cargo",
                "llvm-cov",
                "nextest",
                "--workspace",
                "--all-features",
                "--lcov",
                "--output-path",
                "target/llvm-cov/coverage.lcov",
            ]
        )
        result = subprocess.run(
            ["cargo", "llvm-cov", "report"],
            check=True,
            env=os.environ.copy(),
            text=True,
            capture_output=True,
        )

        # print(result.stdout, end="")

        def colorize(percent_str: str) -> str:
            value = float(percent_str.rstrip("%"))
            reset = "\033[0m"
            bold = "\033[1m"

            if value < 30:
                color = "\033[91m"   # bright red
            elif value < 50:
                color = "\033[31m"   # red
            elif value < 80:
                color = "\033[33m"   # yellow
            else:
                color = "\033[32m"   # green

            return f"{bold}{color}{percent_str}{reset}"

        total = None
        for line in result.stdout.splitlines():
            if line.strip().startswith("TOTAL"):
                total = line.split()
                break

        if not total or len(total) < 10:
            print("could not parse coverage summary")
            sys.exit(1)

        region_pct = total[3]
        function_pct = total[6]
        line_pct = total[9]

        print("\ncoverage summary")
        print(f"  regions:   {colorize(region_pct)}")
        print(f"  functions: {colorize(function_pct)}")
        print(f"  lines:     {colorize(line_pct)}")
    elif cmd == "mutants":
        result = subprocess.run(["cargo", "mutants"], env=os.environ.copy())
        if result.returncode == 2:
            print("cargo-mutants found surviving mutants")
            return
        if result.returncode != 0:
            raise subprocess.CalledProcessError(result.returncode, ["cargo", "mutants"])


if __name__ == "__main__":
    main()
