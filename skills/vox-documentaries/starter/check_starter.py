"""Small behavioral check: creation, customization, containment and preservation."""
import contextlib
import importlib.util
import io
import json
from pathlib import Path
import sys
import tempfile

spec = importlib.util.spec_from_file_location("vox", Path(__file__).with_name("vox.py"))
vox = importlib.util.module_from_spec(spec)
spec.loader.exec_module(vox)


def invoke(*args):
    sys.argv = ["vox.py", *args]
    with contextlib.redirect_stdout(io.StringIO()):
        vox.main()


with tempfile.TemporaryDirectory(prefix="vox-starter-check-") as temp:
    vox.WORKSPACE = Path(temp)
    invoke("new", "test-film", "--title", "A question?", "--seconds", "90")
    project = vox.WORKSPACE / "test-film"
    original = (project / "project.json").read_bytes()
    assert json.loads(original)["intendedDurationSeconds"] == 90
    assert len(list((project / "assets").glob("*.svg"))) == 5
    assert "A question?" in (project / "style.js").read_text()
    try:
        invoke("new", "test-film", "--title", "Overwrite?")
        raise AssertionError("Existing project was overwritten")
    except FileExistsError:
        assert (project / "project.json").read_bytes() == original
    with contextlib.redirect_stderr(io.StringIO()):
        try:
            invoke("new", "../escape", "--title", "Escape?")
            raise AssertionError("Traversal accepted")
        except SystemExit as error:
            assert error.code == 2
    style = json.loads((project / "style.json").read_text())
    style["accentColor"] = "#8353bf"
    (project / "style.json").write_text(json.dumps(style))
    invoke("preview", str(project))
    assert "#8353bf" in (project / "style.js").read_text()
    style["accentColor"] = "not-a-color"
    (project / "style.json").write_text(json.dumps(style))
    try:
        invoke("preview", str(project))
        raise AssertionError("Invalid style accepted")
    except ValueError:
        assert "#8353bf" in (project / "style.js").read_text()
print("PASS: isolated starter, customization, traversal rejection and overwrite preservation")
