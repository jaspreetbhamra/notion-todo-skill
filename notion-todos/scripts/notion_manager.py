#!/usr/bin/env python3
"""
Notion ToDo Manager
Handles creating and managing todo lists in Notion with automatic sub-page creation.
"""

import json
import sys
from typing import Dict, List, Optional, Tuple

import requests


class NotionTodoManager:
    def __init__(self, api_key: str, parent_page_id: str):
        """
        Initialize the Notion ToDo Manager.

        Args:
            api_key: Notion integration token (starts with 'secret_')
            parent_page_id: The ID of the main ToDos page
        """
        self.api_key = api_key
        self.parent_page_id = parent_page_id
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "Notion-Version": "2022-06-28",
        }
        self.base_url = "https://api.notion.com/v1"

    def find_or_create_project_page(self, project_name: str) -> Tuple[str, bool]:
        """
        Find a project sub-page by name, or create it if it doesn't exist.

        Args:
            project_name: Name of the project (e.g., "Music Production")

        Returns:
            Tuple of (page_id, was_created)
        """
        # First, try to find existing page
        existing_page = self._find_child_page(self.parent_page_id, project_name)
        if existing_page:
            return existing_page, False

        # Create new page if not found
        new_page_id = self._create_project_page(project_name)
        return new_page_id, True

    def _find_child_page(self, parent_id: str, page_name: str) -> Optional[str]:
        """Search for a child page by name."""
        url = f"{self.base_url}/blocks/{parent_id}/children"

        try:
            response = requests.get(url, headers=self.headers)
            response.raise_for_status()
            data = response.json()

            # Normalize search name for comparison
            search_name = page_name.lower().strip()

            for block in data.get("results", []):
                if block["type"] == "child_page":
                    page_title = (
                        block.get("child_page", {}).get("title", "").lower().strip()
                    )
                    if page_title == search_name:
                        return block["id"]

            return None

        except requests.exceptions.RequestException as e:
            print(f"Error searching for page: {e}", file=sys.stderr)
            return None

    def _create_project_page(self, project_name: str) -> str:
        """Create a new project sub-page."""
        url = f"{self.base_url}/pages"

        payload = {
            "parent": {"page_id": self.parent_page_id},
            "properties": {"title": {"title": [{"text": {"content": project_name}}]}},
        }

        try:
            response = requests.post(url, headers=self.headers, json=payload)
            response.raise_for_status()
            data = response.json()
            return data["id"]

        except requests.exceptions.RequestException as e:
            print(f"Error creating page: {e}", file=sys.stderr)
            raise

    def add_todos(self, page_id: str, todos: List[Dict]) -> bool:
        """
        Add todo items to a page.

        Args:
            page_id: The ID of the page to add todos to
            todos: List of todo dictionaries with structure:
                   {
                       "text": "Task text",
                       "checked": False,
                       "children": [...]  # Optional nested tasks
                   }

        Returns:
            True if successful, False otherwise
        """
        url = f"{self.base_url}/blocks/{page_id}/children"

        # Convert todos to Notion blocks
        blocks = self._todos_to_blocks(todos)

        payload = {"children": blocks}

        try:
            response = requests.patch(url, headers=self.headers, json=payload)
            response.raise_for_status()
            return True

        except requests.exceptions.RequestException as e:
            print(f"Error adding todos: {e}", file=sys.stderr)
            if response is not None:
                print(f"Response: {response.text}", file=sys.stderr)
            return False

    def _todos_to_blocks(self, todos: List[Dict]) -> List[Dict]:
        """Convert todo dictionaries to Notion block format."""
        blocks = []

        for todo in todos:
            block = {
                "object": "block",
                "type": "to_do",
                "to_do": {
                    "rich_text": [{"type": "text", "text": {"content": todo["text"]}}],
                    "checked": todo.get("checked", False),
                },
            }

            # Add nested children if present
            if "children" in todo and todo["children"]:
                block["to_do"]["children"] = self._todos_to_blocks(todo["children"])

            blocks.append(block)

        return blocks


def main():
    """
    Command-line interface for the Notion ToDo Manager.

    Usage:
        python notion_manager.py <api_key> <parent_page_id> <project_name> <todos_json>
    """
    if len(sys.argv) != 5:
        print(
            "Usage: python notion_manager.py <api_key> <parent_page_id> <project_name> <todos_json>"
        )
        sys.exit(1)

    api_key = sys.argv[1]
    parent_page_id = sys.argv[2]
    project_name = sys.argv[3]
    todos_json = sys.argv[4]

    # Parse todos
    try:
        todos = json.loads(todos_json)
    except json.JSONDecodeError as e:
        print(f"Error parsing todos JSON: {e}", file=sys.stderr)
        sys.exit(1)

    # Initialize manager
    manager = NotionTodoManager(api_key, parent_page_id)

    # Find or create project page
    print(f"Looking for project: {project_name}")
    page_id, was_created = manager.find_or_create_project_page(project_name)

    if was_created:
        print(f"✨ Created new project page: {project_name}")
    else:
        print(f"✓ Found existing project page: {project_name}")

    # Add todos
    print(f"Adding {len(todos)} todo item(s)...")
    success = manager.add_todos(page_id, todos)

    if success:
        print("✅ Successfully added todos!")
        print(f"Page ID: {page_id}")
    else:
        print("❌ Failed to add todos")
        sys.exit(1)


if __name__ == "__main__":
    main()
