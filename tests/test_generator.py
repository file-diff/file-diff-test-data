import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from file_diff_test_data.generator import GenerationConfig, generate_tree


class GeneratorTests(unittest.TestCase):
    def test_generate_tree_creates_nested_multiformat_output(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir) / "output"
            generate_tree(
                GenerationConfig(
                    output_dir=root,
                    depth=2,
                    max_subdirs=2,
                    files_per_directory=7,
                    seed=11,
                )
            )

            self.assertTrue(root.exists())
            all_paths = list(root.rglob("*"))
            self.assertTrue(any(path.is_dir() for path in all_paths))

            files = [path for path in all_paths if path.is_file()]
            suffixes = {path.suffix for path in files}
            self.assertTrue({".cpp", ".js", ".html", ".txt", ".json", ".md", ".png"}.issubset(suffixes))
            self.assertTrue(any(any(ord(char) > 127 for char in path.name) for path in files))

            png_files = [path for path in files if path.suffix == ".png"]
            self.assertTrue(png_files)
            self.assertEqual(png_files[0].read_bytes()[:8], b"\x89PNG\r\n\x1a\n")


if __name__ == "__main__":
    unittest.main()
