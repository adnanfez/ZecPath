from pathlib import Path

from main import run_demo


def test_logging_file_is_created() -> None:
    run_demo()
    assert Path("logs/ai_system.log").exists()
