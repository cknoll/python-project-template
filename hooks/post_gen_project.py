"""
Executed by cookiecutter inside the freshly generated project directory.

- extends `.gitignore` with the patterns from the environment variable `GIT_IGNORE_CONTENT`
- initializes a git repository and creates a first commit
"""

import os
import subprocess
import sys

COMMIT_MSG = "chore: first commit based on personal default cookiecutter template"


def warn(msg):
    print(f"post_gen_project: WARNING: {msg}", file=sys.stderr)


def get_env_ignore_patterns():
    content = os.environ.get("GIT_IGNORE_CONTENT", "").strip()
    if not content:
        warn("environment variable GIT_IGNORE_CONTENT is not set or empty")
        return []
    if "\n" in content:
        patterns = content.splitlines()
    else:
        # no line breaks: assume whitespace separated patterns
        patterns = content.split()
    return [p.strip() for p in patterns if p.strip()]


def update_gitignore():
    path = ".gitignore"
    if os.path.exists(path):
        with open(path) as fp:
            lines = fp.read().splitlines()
    else:
        lines = []

    new_patterns = [p for p in get_env_ignore_patterns() if p not in lines]
    if new_patterns:
        lines.extend(["", "# from $GIT_IGNORE_CONTENT", *new_patterns])

    with open(path, "w") as fp:
        fp.write("\n".join(lines) + "\n")


def git(*args):
    subprocess.run(["git", *args], check=True)


def init_repo():
    try:
        git("init", "--quiet")
        git("add", "--all")
        git("commit", "--quiet", "-m", COMMIT_MSG)
    except (OSError, subprocess.CalledProcessError) as ex:
        warn(f"git setup failed: {ex}")


def main():
    update_gitignore()
    init_repo()


if __name__ == "__main__":
    main()
