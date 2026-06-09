from __future__ import annotations

import contextlib
import io
import json
import unittest
from unittest import mock

from tools import run_phase1


class RunPhase1CliTests(unittest.TestCase):
    def test_render_pages_flag_matches_spec_command(self) -> None:
        captured: dict[str, object] = {}

        def fake_run_phase1(*args: object, **kwargs: object) -> dict[str, object]:
            captured["args"] = args
            captured["kwargs"] = kwargs
            return {"status": "passed"}

        stdout = io.StringIO()
        with (
            mock.patch.object(run_phase1, "run_phase1", side_effect=fake_run_phase1),
            contextlib.redirect_stdout(stdout),
        ):
            code = run_phase1.main(["--render-pages", "--dpi", "120", "--no-equivalence-check"])

        self.assertEqual(code, 0)
        self.assertEqual(captured["kwargs"], {"render_pages": True, "dpi": 120, "check_equivalence": False})
        self.assertEqual(json.loads(stdout.getvalue()), {"status": "passed"})

    def test_no_render_pages_remains_available_as_opt_out(self) -> None:
        captured: dict[str, object] = {}

        def fake_run_phase1(*args: object, **kwargs: object) -> dict[str, object]:
            captured["kwargs"] = kwargs
            return {"status": "passed"}

        with (
            mock.patch.object(run_phase1, "run_phase1", side_effect=fake_run_phase1),
            contextlib.redirect_stdout(io.StringIO()),
        ):
            code = run_phase1.main(["--no-render-pages"])

        self.assertEqual(code, 0)
        self.assertEqual(captured["kwargs"], {"render_pages": False, "dpi": 120, "check_equivalence": True})


if __name__ == "__main__":
    unittest.main()
