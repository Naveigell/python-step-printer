import pytest
from step_printer import step, reset_current_step


@pytest.fixture(autouse=True)
def reset_before_each():
    reset_current_step()


def test_default_step_increments(capsys):
    step("First task")
    step("Second task")
    captured = capsys.readouterr()
    assert "[1] First task" in captured.out
    assert "[2] Second task" in captured.out


def test_without_step_does_not_increment(capsys):
    step("Note", {"with_step": False})
    step("Actual step")
    captured = capsys.readouterr()
    assert "[-] Note" in captured.out
    assert "[1] Actual step" in captured.out


def test_reset_current_step(capsys):
    step("Step one")
    reset_current_step()
    step("Step one again")
    captured = capsys.readouterr()
    assert captured.out.count("[1]") == 2


def test_invalid_config_raises_type_error():
    with pytest.raises(TypeError, match="Config must be a dictionary"):
        step("Bad config", "not-a-dict")
