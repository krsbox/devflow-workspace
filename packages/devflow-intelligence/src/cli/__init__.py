"""
CLI interface components.
"""

import logging

from src.cli.interactive import InteractiveCLI
from src.core.config import config

logger = logging.getLogger(__name__)


def main():
    """
    Main entry point for the DevFlow Intelligence CLI.
    Initializes configuration and starts the interactive shell.
    """
    logger.info("DevFlow Intelligence CLI starting...")

    # The global 'config' object is already initialized on import of src.core.config
    # We can access settings directly via 'config.SETTING_NAME'

    # Initialize and run the interactive CLI
    cli = InteractiveCLI(config=config)
    cli.cmdloop()

    logger.info("DevFlow Intelligence CLI exited.")


if __name__ == "__main__":
    main()
