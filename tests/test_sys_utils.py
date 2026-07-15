from src.sys_utils import system_info, which, run_command


class TestSystemInfo:
    def test_returns_dict(self):
        info = system_info()
        assert "os" in info
        assert "python_version" in info
        assert "hostname" in info


class TestWhich:
    def test_finds_python(self):
        result = which("python")
        assert result is not None

    def test_nonexistent(self):
        assert which("nonexistent-command-12345") is None


class TestRunCommand:
    def test_valid_command(self):
        result = run_command(["python", "-c", "print('hi')"])
        assert result["returncode"] == 0
        assert "hi" in result["stdout"]

    def test_nonexistent_command(self):
        result = run_command(["nonexistent-cmd"])
        assert result["returncode"] == -1
