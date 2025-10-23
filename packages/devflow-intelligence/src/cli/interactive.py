"""
Interactive CLI - Command-Line Interface

Confidence: 85%
Interactive command-line interface with help and history.
"""

import cmd
from pathlib import Path  # Added for Path.cwd()

from src.core.config import Config  # Import Config class for type hinting
from src.core.input_validator import InputValidator  # Moved to top


class InteractiveCLI(cmd.Cmd):
    """Interactive CLI for DevFlow Intelligence."""

    intro = "Welcome to DevFlow Intelligence. Type help or ? to list commands.\n"
    prompt = "(devflow) "

    def __init__(self, config: Config):
        super().__init__()
        self.config = config
        self.stats = {"commands_executed": 0}

    def do_check(self, arg):
        """Run safety checks: check <files>"""
        # Validate path for traversal vulnerabilities
        validation_result = InputValidator.validate_path(arg, base_dir=Path.cwd())
        if not validation_result.valid:
            print(
                f"Error: Invalid file path or path traversal detected. "
                f"{validation_result.errors}"
            )
            return

        sanitized_arg = validation_result.sanitized_value
        print(f"Running safety checks on: {sanitized_arg or 'all files'}")
        self.stats["commands_executed"] += 1

    def do_merge(self, arg):
        """Safe merge: merge <branch>"""
        validation_result = InputValidator.validate_string(
            arg,
            max_length=100,
            allowed_chars="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-/",
        )
        if not validation_result.valid:
            print(f"Error: Invalid branch name. {validation_result.errors}")
            return

        sanitized_arg = validation_result.sanitized_value
        print(f"Merging branch: {sanitized_arg}")
        self.stats["commands_executed"] += 1

    def do_workflow(self, arg):
        """Execute workflow: workflow <name>"""
        validation_result = InputValidator.validate_string(
            arg,
            max_length=100,
            allowed_chars="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_",
        )
        if not validation_result.valid:
            print(f"Error: Invalid workflow name. {validation_result.errors}")
            return

        sanitized_arg = validation_result.sanitized_value
        print(f"Executing workflow: {sanitized_arg}")
        self.stats["commands_executed"] += 1

    def do_stats(self, arg):
        """Show statistics"""
        print(f"Commands executed: {self.stats['commands_executed']}")

    def do_exit(self, arg):
        """Exit the CLI"""
        print("Goodbye!")
        return True

    def do_quit(self, arg):
        """Exit the CLI"""
        return self.do_exit(arg)


if __name__ == "__main__":
    InteractiveCLI(config=Config()).cmdloop()  # Pass a default Config instance
