import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import main


class MainModuleTests(unittest.TestCase):
    def test_load_config_reads_project_settings(self):
        config = main.load_config(ROOT / "config.yaml")

        self.assertEqual(config["llm"]["provider"], "groq")
        self.assertEqual(config["embeddings"]["dimension"], 384)
        self.assertEqual(config["pinecone"]["index_name"], "nyayasaathi-legal")

    def test_get_app_info_returns_bootstrap_details(self):
        info = main.get_app_info(ROOT / "config.yaml")

        self.assertEqual(info["project_name"], "NyayaSaathi")
        self.assertEqual(info["llm_provider"], "groq")
        self.assertEqual(info["vector_index"], "nyayasaathi-legal")


if __name__ == "__main__":
    unittest.main()
