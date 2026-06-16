"""
Automation Script - File organization and backup utility
Automates common repetitive tasks for file management.
"""
import os
import shutil
from pathlib import Path
from datetime import datetime

class FileOrganizer:
    """Automatically organize files by type."""
    
    FILE_TYPES = {
        'documents': ['pdf', 'docx', 'txt', 'md'],
        'images': ['jpg', 'jpeg', 'png', 'gif', 'svg'],
        'videos': ['mp4', 'avi', 'mov'],
        'archives': ['zip', 'tar', 'gz', 'rar'],
        'code': ['py', 'js', 'html', 'css', 'json']
    }
    
    def organize_directory(self, source_dir: str, target_dir: str) -> Dict[str, int]:
        """Organize files in directory by type."""
        os.makedirs(target_dir, exist_ok=True)
        counts = {}
        
        for file_path in Path(source_dir).iterdir():
            if file_path.is_file():
                ext = file_path.suffix.lstrip('.').lower()
                category = self._get_category(ext)
                target_folder = os.path.join(target_dir, category)
                os.makedirs(target_folder, exist_ok=True)
                shutil.copy2(file_path, target_folder)
                counts[category] = counts.get(category, 0) + 1
        
        return counts
    
    def _get_category(self, ext: str) -> str:
        for category, extensions in self.FILE_TYPES.items():
            if ext in extensions:
                return category
        return 'other'

class BackupManager:
    """Automated backup utility."""
    
    def create_backup(self, source: str, backup_dir: str) -> str:
        """Create timestamped backup of directory."""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        backup_name = f"backup_{timestamp}"
        target = os.path.join(backup_dir, backup_name)
        shutil.copytree(source, target)
        return target
    
    def cleanup_old_backups(self, backup_dir: str, keep_days: int = 7) -> List[str]:
        """Remove backups older than specified days."""
        deleted = []
        cutoff = datetime.now() - timedelta(days=keep_days)
        for item in Path(backup_dir).iterdir():
            if item.is_dir() and item.name.startswith('backup_'):
                mtime = datetime.fromtimestamp(item.stat().st_mtime)
                if mtime < cutoff:
                    shutil.rmtree(item)
                    deleted.append(item.name)
        return deleted

if __name__ == "__main__":
    print("Automation Script loaded")
