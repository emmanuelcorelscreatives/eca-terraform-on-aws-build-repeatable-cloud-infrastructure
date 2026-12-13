#!/usr/bin/env python3
"""Exercise vendored releases over an ephemeral loopback port. No AWS or boot changes."""
import base64
import hashlib
import http.client
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import threading
import unittest
from unittest.mock import patch

MODULE = Path(__file__).resolve().parents[1] / "modules" / "app_environment"


class ReleaseChecks(unittest.TestCase):
    def test_manifest_bootstrap_and_health(self):
        releases = json.loads((MODULE / "releases/manifest.json").read_text())
        self.assertEqual(set(releases), {"1.0.0", "1.1.0"})
        for version, row in releases.items():
            with self.subTest(version=version):
                artifact = MODULE / "releases" / row["file"]
                payload = artifact.read_bytes()
                digest = hashlib.sha256(payload).hexdigest()
                self.assertEqual(digest, row["sha256"])
                for environment in ("dev", "staging"):
                    with self.subTest(environment=environment):
                        template = (MODULE / "app.sh.tftpl").read_text()
                        rendered = (template.replace("${app_b64}", base64.b64encode(payload).decode())
                                    .replace("${sha256}", digest).replace("${environment}", environment))
                        self.assertNotIn("${", rendered)
                        self.assertLess(len(rendered.encode()), 16384)
                        subprocess.run(["bash", "-n"], input=rendered, text=True, check=True, timeout=5)
                        self.check_health(artifact, version, environment)

    def check_health(self, artifact, version, environment):
        spec = importlib.util.spec_from_file_location("lab_release", artifact)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        with patch.dict(os.environ, {"LAB_ENVIRONMENT": environment}):
            with module.HTTPServer(("127.0.0.1", 0), module.HealthHandler) as server:
                worker = threading.Thread(target=server.serve_forever, daemon=True)
                worker.start()
                try:
                    for path, code, expected in (
                        ("/health", 200, {"status": "ok", "environment": environment, "version": version}),
                        ("/missing", 404, {"status": "not found"}),
                    ):
                        connection = http.client.HTTPConnection("127.0.0.1", server.server_port, timeout=3)
                        try:
                            connection.request("GET", path)
                            response = connection.getresponse()
                            self.assertEqual(response.status, code)
                            self.assertEqual(response.getheader("Content-Type"), "application/json")
                            self.assertEqual(json.loads(response.read()), expected)
                        finally:
                            connection.close()
                finally:
                    server.shutdown()
                    worker.join(timeout=3)
                    self.assertFalse(worker.is_alive())


if __name__ == "__main__":
    unittest.main(verbosity=2)
