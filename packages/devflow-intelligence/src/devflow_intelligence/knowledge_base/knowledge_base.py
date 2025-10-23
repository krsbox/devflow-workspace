import os

import yaml


class KnowledgeBase:
    def __init__(self, kb_directory="knowledge-base"):
        self.kb_directory = os.path.join(
            os.path.dirname(__file__), "..", "..", "..", "docs", kb_directory
        )
        os.makedirs(self.kb_directory, exist_ok=True)

    def save_knowledge(self, file_name, data, description=""):
        """Saves knowledge to a markdown file with YAML front matter."""
        file_path = os.path.join(self.kb_directory, file_name)
        with open(file_path, "w") as f:
            f.write("---")
            f.write(yaml.dump({"description": description}))
            f.write("---")
            if isinstance(data, list):
                for item in data:
                    f.write(f"- {item}")
            else:
                f.write(str(data))
        print(f"Knowledge saved to {file_path}")

    def load_knowledge(self, file_name):
        """Loads knowledge from a markdown file."""
        file_path = os.path.join(self.kb_directory, file_name)
        if not os.path.exists(file_path):
            return None, None

        with open(file_path) as f:
            content = f.read()
            parts = content.split("---")
            if len(parts) < 3:
                return None, content  # No front matter

            front_matter_str = parts[1]
            main_content = "---".join(parts[2:])

            try:
                metadata = yaml.safe_load(front_matter_str)
            except yaml.YAMLError:
                metadata = None

            return metadata, main_content


if __name__ == "__main__":
    # Example usage:
    kb = KnowledgeBase()
    ignore_patterns = ["*.log", "*.tmp", "node_modules/"]
    kb.save_knowledge(
        "ignore_patterns.md", ignore_patterns, "Consolidated ignore patterns for the workspace."
    )

    metadata, patterns = kb.load_knowledge("ignore_patterns.md")
    if metadata:
        print("Description:", metadata.get("description"))
    if patterns:
        print("Patterns:", patterns)
