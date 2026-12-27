import os, subprocess, sys, tempfile, pathlib
def test_main():
    with tempfile.TemporaryDirectory() as td:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=td)
        r = subprocess.run([sys.executable, "main.py"], cwd=pathlib.Path(__file__).parent, env=env, capture_output=True, text=True)
        assert r.returncode == 0, r.stderr
        assert list(pathlib.Path(td).iterdir()), "no output written"
