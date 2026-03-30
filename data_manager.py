import json
import logging
import os
import sys
import uuid
from typing import Any, Dict, List, Optional


logger = logging.getLogger(__name__)


def generate_id() -> str:
    return uuid.uuid4().hex


def get_app_dir() -> str:
    if getattr(sys, "frozen", False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))


class DataManager:
    def __init__(self, filename: str = "projects.json") -> None:
        self.filepath = os.path.join(get_app_dir(), filename)
        self.data: Dict[str, Any] = {"projects": []}
        logger.info("DataManager initialized, filepath=%s", self.filepath)
        self.load()

    def load(self) -> None:
        logger.info("Loading data from %s", self.filepath)

        if not os.path.exists(self.filepath):
            logger.info("projects.json not found, creating new empty file")
            self.data = {"projects": []}
            self.save()
            return

        try:
            with open(self.filepath, "r", encoding="utf-8") as f:
                content = f.read().strip()

            if not content:
                logger.warning("projects.json exists but is empty, recreating structure")
                self.data = {"projects": []}
                self.save()
                return

            self.data = json.loads(content)

            if "projects" not in self.data or not isinstance(self.data["projects"], list):
                logger.warning("projects.json has invalid structure, resetting file")
                self.data = {"projects": []}
                self.save()
                return

            logger.info("Loaded %d projects", len(self.data["projects"]))

        except Exception:
            logger.exception("Failed to load projects.json, resetting file")
            self.data = {"projects": []}
            self.save()

    def save(self) -> None:
        try:
            folder = os.path.dirname(self.filepath)
            if folder:
                os.makedirs(folder, exist_ok=True)

            with open(self.filepath, "w", encoding="utf-8") as f:
                json.dump(self.data, f, ensure_ascii=False, indent=2)
                f.flush()
                os.fsync(f.fileno())

            logger.info("Saved projects.json successfully, projects=%d", len(self.data.get("projects", [])))
        except Exception:
            logger.exception("Failed to save projects.json")
            raise

    def get_projects(self) -> List[Dict[str, Any]]:
        return self.data["projects"]

    def get_project(self, project_id: str) -> Optional[Dict[str, Any]]:
        for project in self.data["projects"]:
            if project["id"] == project_id:
                return project
        return None

    def create_project(self, name: str) -> Dict[str, Any]:
        name = name.strip()
        logger.info("create_project called with name=%r", name)
        if not name:
            raise ValueError("Project name cannot be empty")

        project = {
            "id": generate_id(),
            "name": name,
            "blocks": []
        }
        self.data["projects"].append(project)
        logger.info("Project appended, total projects now=%d", len(self.data["projects"]))
        self.save()
        return project

    def rename_project(self, project_id: str, new_name: str) -> bool:
        project = self.get_project(project_id)
        if not project:
            logger.warning("rename_project: project not found id=%s", project_id)
            return False

        new_name = new_name.strip()
        if not new_name:
            logger.warning("rename_project: empty new_name")
            return False

        project["name"] = new_name
        self.save()
        return True

    def delete_project(self, project_id: str) -> bool:
        before = len(self.data["projects"])
        self.data["projects"] = [p for p in self.data["projects"] if p["id"] != project_id]
        changed = len(self.data["projects"]) != before
        logger.info("delete_project id=%s changed=%s", project_id, changed)
        if changed:
            self.save()
        return changed

    def create_block(self, project_id: str, block_name: str) -> Optional[Dict[str, Any]]:
        logger.info("create_block called project_id=%s block_name=%r", project_id, block_name)
        project = self.get_project(project_id)
        if not project:
            logger.warning("create_block: project not found id=%s", project_id)
            return None

        block_name = block_name.strip()
        if not block_name:
            logger.warning("create_block: empty block_name")
            return None

        block = {
            "id": generate_id(),
            "name": block_name,
            "entries": []
        }
        project["blocks"].append(block)
        self.save()
        return block

    def get_block(self, project_id: str, block_id: str) -> Optional[Dict[str, Any]]:
        project = self.get_project(project_id)
        if not project:
            return None

        for block in project["blocks"]:
            if block["id"] == block_id:
                return block
        return None

    def rename_block(self, project_id: str, block_id: str, new_name: str) -> bool:
        block = self.get_block(project_id, block_id)
        if not block:
            logger.warning("rename_block: block not found block_id=%s", block_id)
            return False

        new_name = new_name.strip()
        if not new_name:
            logger.warning("rename_block: empty new_name")
            return False

        block["name"] = new_name
        self.save()
        return True

    def delete_block(self, project_id: str, block_id: str) -> bool:
        project = self.get_project(project_id)
        if not project:
            logger.warning("delete_block: project not found project_id=%s", project_id)
            return False

        before = len(project["blocks"])
        project["blocks"] = [b for b in project["blocks"] if b["id"] != block_id]
        changed = len(project["blocks"]) != before
        logger.info("delete_block project_id=%s block_id=%s changed=%s", project_id, block_id, changed)
        if changed:
            self.save()
        return changed

    def create_entry(self, project_id: str, block_id: str, title: str = "Новая запись") -> Optional[Dict[str, Any]]:
        logger.info("create_entry called project_id=%s block_id=%s title=%r", project_id, block_id, title)
        block = self.get_block(project_id, block_id)
        if not block:
            logger.warning("create_entry: block not found block_id=%s", block_id)
            return None

        entry = {
            "id": generate_id(),
            "title": title.strip(),
            "value": "",
            "comment": ""
        }
        block["entries"].append(entry)
        self.save()
        return entry

    def get_entry(self, project_id: str, block_id: str, entry_id: str) -> Optional[Dict[str, Any]]:
        block = self.get_block(project_id, block_id)
        if not block:
            return None

        for entry in block["entries"]:
            if entry["id"] == entry_id:
                return entry
        return None

    def update_entry(self, project_id: str, block_id: str, entry_id: str, title: str, value: str, comment: str) -> bool:
        entry = self.get_entry(project_id, block_id, entry_id)
        if not entry:
            logger.warning("update_entry: entry not found entry_id=%s", entry_id)
            return False

        entry["title"] = title
        entry["value"] = value
        entry["comment"] = comment
        self.save()
        return True

    def delete_entry(self, project_id: str, block_id: str, entry_id: str) -> bool:
        block = self.get_block(project_id, block_id)
        if not block:
            logger.warning("delete_entry: block not found block_id=%s", block_id)
            return False

        before = len(block["entries"])
        block["entries"] = [e for e in block["entries"] if e["id"] != entry_id]
        changed = len(block["entries"]) != before
        logger.info("delete_entry block_id=%s entry_id=%s changed=%s", block_id, entry_id, changed)
        if changed:
            self.save()
        return changed

    def project_matches_search(self, project: Dict[str, Any], query: str) -> bool:
        q = query.strip().lower()
        if not q:
            return True
        if q in project["name"].lower():
            return True
        for block in project.get("blocks", []):
            if q in block["name"].lower():
                return True
            for entry in block.get("entries", []):
                text = " ".join([entry.get("title", ""), entry.get("value", ""), entry.get("comment", "")]).lower()
                if q in text:
                    return True
        return False

    def block_matches_search(self, block: Dict[str, Any], query: str) -> bool:
        q = query.strip().lower()
        if not q:
            return True
        if q in block["name"].lower():
            return True
        for entry in block.get("entries", []):
            text = " ".join([entry.get("title", ""), entry.get("value", ""), entry.get("comment", "")]).lower()
            if q in text:
                return True
        return False

    def entry_matches_search(self, entry: Dict[str, Any], query: str) -> bool:
        q = query.strip().lower()
        if not q:
            return True
        text = " ".join([entry.get("title", ""), entry.get("value", ""), entry.get("comment", "")]).lower()
        return q in text
