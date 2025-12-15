import compileall, subprocess

compileall.compile_dir(".", force=True)
subprocess.run(["python3", "tests.py"])