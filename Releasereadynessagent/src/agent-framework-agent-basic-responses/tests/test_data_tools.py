import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import main


DATA_DIR = Path(main.__file__).parent / "data"


def load_bundled_json(filename: str) -> dict:
    with (DATA_DIR / filename).open(encoding="utf-8") as data_file:
        return json.load(data_file)


class DataToolTests(unittest.IsolatedAsyncioTestCase):
    async def test_application_status_matches_bundled_data(self):
        actual = await main.get_application_status.invoke(arguments={}, skip_parsing=True)

        self.assertEqual(actual, load_bundled_json("application_status.json"))

    async def test_build_status_matches_bundled_data(self):
        actual = await main.get_build_status.invoke(arguments={}, skip_parsing=True)

        self.assertEqual(actual, load_bundled_json("build_status.json"))

    async def test_open_issues_returns_only_open_issues_from_bundled_data(self):
        actual = await main.get_open_issues.invoke(arguments={}, skip_parsing=True)
        expected = load_bundled_json("open_issues.json")
        expected["issues"] = [
            issue for issue in expected["issues"] if issue["status"].casefold() == "open"
        ]

        self.assertEqual(actual, expected)

    async def test_tools_propagate_invalid_json(self):
        tool_files = (
            (main.get_application_status, "application_status.json"),
            (main.get_build_status, "build_status.json"),
            (main.get_open_issues, "open_issues.json"),
        )

        with TemporaryDirectory() as temp_dir:
            data_dir = Path(temp_dir)
            for _, filename in tool_files:
                (data_dir / filename).write_text("{invalid json", encoding="utf-8")

            with patch.object(main, "DATA_DIR", data_dir):
                for data_tool, _ in tool_files:
                    with self.subTest(tool=data_tool.name):
                        with self.assertRaises(json.JSONDecodeError):
                            await data_tool.invoke(arguments={}, skip_parsing=True)


if __name__ == "__main__":
    unittest.main()
