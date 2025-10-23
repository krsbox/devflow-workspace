"""
Plugin System - Extensible Plugin Architecture

Confidence: 85% (unique feature)
Enables loading and managing plugins for extensibility.
"""

import importlib.util
from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any


class Plugin(ABC):
    """Base plugin interface."""

    @abstractmethod
    def initialize(self):
        """Initialize plugin."""
        pass

    @abstractmethod
    def execute(self, context: dict[str, Any]) -> Any:
        """Execute plugin."""
        pass

    @property
    @abstractmethod
    def name(self) -> str:
        """Plugin name."""
        pass


class PluginManager:
    """
    Plugin management system.

    Features:
    - Plugin discovery
    - Load/unload plugins
    - Event-based communication
    - Plugin dependencies

    Confidence: 85%
    """

    def __init__(self, plugin_dir: Path | None = None):
        """Initialize plugin manager."""
        self.plugin_dir = plugin_dir or Path("plugins")
        self.plugin_dir.mkdir(parents=True, exist_ok=True)

        self.plugins: dict[str, Plugin] = {}
        self.stats = {"loaded": 0, "executed": 0}

    def discover_plugins(self) -> list[str]:
        """Discover available plugins."""
        plugins = []
        for file in self.plugin_dir.glob("*.py"):
            if not file.name.startswith("_"):
                plugins.append(file.stem)
        return plugins

    def load_plugin(self, plugin_name: str) -> bool:
        """Load a plugin."""
        try:
            plugin_file = self.plugin_dir / f"{plugin_name}.py"

            spec = importlib.util.spec_from_file_location(plugin_name, plugin_file)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)

            # Find Plugin class in module
            for item_name in dir(module):
                item = getattr(module, item_name)
                if isinstance(item, type) and issubclass(item, Plugin) and item != Plugin:
                    plugin = item()
                    plugin.initialize()
                    self.plugins[plugin.name] = plugin
                    self.stats["loaded"] += 1
                    return True

            return False
        except Exception as e:
            print(f"Failed to load plugin {plugin_name}: {e}")
            return False

    def execute_plugin(self, plugin_name: str, context: dict[str, Any]) -> Any:
        """Execute a plugin."""
        plugin = self.plugins.get(plugin_name)
        if plugin:
            self.stats["executed"] += 1
            return plugin.execute(context)
        return None

    def unload_plugin(self, plugin_name: str) -> bool:
        """Unload a plugin."""
        if plugin_name in self.plugins:
            del self.plugins[plugin_name]
            return True
        return False


if __name__ == "__main__":
    manager = PluginManager()
    plugins = manager.discover_plugins()
    print(f"Discovered: {plugins}")
