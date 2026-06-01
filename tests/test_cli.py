import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from repo_launch_kit.cli import render_project

class RepoLaunchKitTest(unittest.TestCase):
    def test_render_python_cli_project(self):
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(lambda: shutil.rmtree(tmp))
        files = render_project("demo-tool", "python-cli", tmp / "demo-tool", "Demo", False)
        self.assertTrue((tmp / "demo-tool" / "README.md").exists())
        self.assertTrue((tmp / "demo-tool" / "src" / "demo_tool" / "cli.py").exists())
        self.assertGreaterEqual(len(files), 4)

if __name__ == "__main__":
    unittest.main()
