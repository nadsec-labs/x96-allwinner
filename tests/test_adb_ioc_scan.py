"""Offline regression checks for IOC matching."""
import importlib.util
import pathlib
import unittest

PATH = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "adb-ioc-scan.py"
SPEC = importlib.util.spec_from_file_location("adb_ioc_scan", PATH)
SCAN = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(SCAN)


class TestNetworkIndicators(unittest.TestCase):
    def test_subdomain(self):
        self.assertTrue(SCAN.match_network("api.drgdj.top", "drgdj.top"))

    def test_domain_suffix_lookalike(self):
        self.assertFalse(SCAN.match_network("drgdj.top.evil.test", "drgdj.top"))

    def test_domain_prefix_lookalike(self):
        self.assertFalse(SCAN.match_network("xdrgdj.top", "drgdj.top"))

    def test_ip_port(self):
        self.assertTrue(SCAN.match_network("47.113.90.237:8081", "47.113.90.237", ip=True))

    def test_ip_prefix_lookalike(self):
        self.assertFalse(SCAN.match_network("147.113.90.237", "47.113.90.237", ip=True))

    def test_case_insensitive(self):
        self.assertTrue(SCAN.match_network("DRGDJ.TOP", "drgdj.top"))

    def test_exact_domain(self):
        self.assertTrue(SCAN.match_network("cbphe.com", "cbphe.com"))


if __name__ == "__main__":
    unittest.main()
