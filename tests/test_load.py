"""Load generator and the optional CPU endpoint, against a loopback server."""
import contextlib
import importlib.util
import io
import threading
import unittest
from unittest.mock import patch

from container_platform.common import ROOT
from container_platform.configuration import inputs, load


def module(path):
    spec=importlib.util.spec_from_file_location(path.replace("/","_"),ROOT/path)
    value=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


class LoadTest(unittest.TestCase):
    def setUp(self):
        self.load=module("scripts/load_test.py")
        self.app=module("examples/sample-api/src/app.py")
        self.server=self.app.Server(("127.0.0.1",0),self.app.Handler)
        thread=threading.Thread(target=self.server.serve_forever,daemon=True)
        thread.start()
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)
        self.base=f"http://127.0.0.1:{self.server.server_port}"
        quiet=patch.object(self.app.Handler,"log_request",lambda *_:None)
        quiet.start()
        self.addCleanup(quiet.stop)

    def test_report_counts_successes_and_failures(self):
        good=self.load.run(self.base+"/health",workers=4,seconds=1,rate=40)
        self.assertEqual(set(good["outcomes"]),{"200"})
        self.assertLessEqual(good["requests"],41)
        self.assertGreater(good["requests"],10)
        self.assertEqual(self.load.run(self.base+"/missing",workers=1,seconds=1,rate=5)["error_percent"],100)

    def test_simultaneous_clients_are_not_refused(self):
        report=self.load.run(self.base+"/health",workers=40,seconds=1)
        self.assertEqual(set(report["outcomes"]),{"200"})

    def test_percentiles(self):
        values=list(range(1,101))
        self.assertEqual([self.load.percentile(values,p) for p in (50,95,99,100)],[50,95,99,100])
        self.assertIsNone(self.load.percentile([],95))

    def test_task_readings_do_not_stop_the_load(self):
        def broken():
            raise RuntimeError("no session")
        report=self.load.run(self.base+"/health",1,1,rate=5,watch=broken,interval=5)
        self.assertEqual(report["tasks"],[{"second":0,"error":"no session"}])
        self.assertEqual(report["error_percent"],0)

    def test_other_hosts_need_confirmation(self):
        with contextlib.redirect_stderr(io.StringIO()) as output, self.assertRaises(SystemExit):
            self.load.main(["https://example.com/"])
        self.assertIn("--confirm-host",output.getvalue())

    def test_work_endpoint_is_closed_by_default_and_bounded(self):
        with patch.dict("os.environ",{"LOAD_TEST":""}):
            self.assertEqual(self.load.run(self.base+"/work",1,1,rate=2)["error_percent"],100)
        with patch.dict("os.environ",{"LOAD_TEST":"enabled"}):
            self.assertEqual(self.load.run(self.base+"/work?ms=20",1,1,rate=5)["error_percent"],0)
        self.assertEqual([self.app.budget(q) for q in ("","ms=20","ms=99999","ms=-5","ms=x")],[50,20,200,1,50])

    def test_https_autoscaling_example(self):
        config=load(ROOT/"examples/https-autoscaling/platform.yaml")
        self.assertEqual(config["mode"],"development")
        digest="111122223333.dkr.ecr.us-east-1.amazonaws.com/demo@sha256:"+"0"*64
        runtime=inputs(config,"runtime",digests={"api":digest})
        self.assertTrue(runtime["alb"]["redirect_http"])
        self.assertEqual(runtime["services"]["api"]["scaling"],{"minimum":2,"maximum":6,"cpu_target":60})


if __name__=="__main__":
    unittest.main()
