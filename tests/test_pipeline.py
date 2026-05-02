from main import run_demo


def test_demo_pipeline_returns_expected_shape() -> None:
    result = run_demo()

    assert "candidate" in result
    assert "screening" in result
    assert "interview_plan" in result
    assert "score" in result
    assert isinstance(result["score"], float)
