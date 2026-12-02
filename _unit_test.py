#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Unit tests for Github-Gemini Subscription Builder (tester.py).
Offline, deterministic, stdlib-only, no live network or Xray binary required.
"""

import argparse
import base64
import json
import os
import tempfile
import threading
import time
import unittest
from unittest import mock

import tester


def _vmess_link(fp=None, add="s.com", port="443", uid="uid", tls="tls", net="tcp", path="/", host=""):
    obj = {
        "add": add,
        "port": port,
        "id": uid,
        "tls": tls,
        "net": net,
        "path": path,
        "ps": "n",
    }
    if host:
        obj["host"] = host
    if fp:
        obj["fp"] = fp
    return "vmess://" + base64.b64encode(json.dumps(obj).encode("utf-8")).decode("ascii")


def _trace_payload(loc, ip, seconds):
    return (
        f"fl=100f1\nh=www.cloudflare.com\nip={ip}\nloc={loc}\n"
        f"{tester.TRACE_TIME_MARKER}{seconds:.4f}"
    )


class TestParsersAndFingerprintDedup(unittest.TestCase):
    def test_protocol_parsers_and_ss_removal(self):
        # vless h2
        o = tester.link_outbound(
            "vless://uuid@h2.example.com:443?security=tls&type=h2&host=h2.example.com&path=%2Fh2&sni=h2.example.com#t"
        )
        self.assertEqual(o["streamSettings"]["network"], "http")
        self.assertEqual(
            o["streamSettings"]["httpSettings"],
            {"path": "/h2", "host": ["h2.example.com"]},
        )

        # vmess h2
        vm = _vmess_link(add="vh2.com", port="443", uid="x", net="h2", path="/vm", host="vh2.com", tls="tls")
        o2 = tester.link_outbound(vm)
        self.assertEqual(o2["streamSettings"]["network"], "http")
        self.assertEqual(o2["streamSettings"]["httpSettings"]["path"], "/vm")

        # trojan h2
        o3 = tester.link_outbound(
            "trojan://pw@th2.com:443?security=tls&sni=th2.com&type=h2&host=th2.com&path=%2Ft#t"
        )
        self.assertEqual(o3["streamSettings"]["network"], "http")
        self.assertIn("host", o3["streamSettings"]["httpSettings"])

        # ss removed
        self.assertNotIn("ss://", tester.SCHEMES)
        self.assertIsNone(
            tester.link_outbound("ss://YWVzLTI1Ni1nY206cGFzcw==@1.2.3.4:443#x")
        )
        links = tester.content_to_links(
            "ss://abc@1.2.3.4:443#x\nvless://u@2.3.4.5:443?security=tls#y"
        )
        self.assertEqual(links, ["vless://u@2.3.4.5:443?security=tls#y"])

        # ws / grpc
        o4 = tester.link_outbound(
            "vless://u@w.com:443?security=tls&type=ws&host=w.com&path=%2Fws#z"
        )
        self.assertEqual(o4["streamSettings"]["wsSettings"]["path"], "/ws")
        o5 = tester.link_outbound(
            "vless://u@g.com:443?security=reality&type=grpc&serviceName=svc&pbk=PK&sid=1&fp=chrome&sni=g.com#z"
        )
        self.assertEqual(o5["streamSettings"]["grpcSettings"]["serviceName"], "svc")

    def test_fingerprint_gate_and_faithful_tls_outbound(self):
        self.assertTrue(tester.link_has_fp("vless://u@a.com:443?security=reality&pbk=X&sni=a.com#r"))
        self.assertTrue(tester.link_has_fp("vless://u@a.com:443?security=tls&fp=chrome&sni=a.com#t"))
        self.assertFalse(tester.link_has_fp("vless://u@a.com:443?security=tls&sni=a.com#t"))
        self.assertFalse(tester.link_has_fp("vless://u@a.com:443?type=tcp#plain"))
        self.assertTrue(tester.link_has_fp("trojan://pw@a.com:443?security=tls&fp=firefox&sni=a.com#t"))
        self.assertFalse(tester.link_has_fp("trojan://pw@a.com:443?security=tls&sni=a.com#t"))
        self.assertTrue(tester.link_has_fp(_vmess_link(fp="chrome")))
        self.assertFalse(tester.link_has_fp(_vmess_link(fp=None)))

        o_nofp = tester.link_outbound("vless://u@t.com:443?security=tls&sni=t.com#z")
        self.assertNotIn("fingerprint", o_nofp["streamSettings"]["tlsSettings"])

        o_safari = tester.link_outbound("vless://u@t.com:443?security=tls&fp=safari&sni=t.com#z")
        self.assertEqual(o_safari["streamSettings"]["tlsSettings"]["fingerprint"], "safari")

        o_real = tester.link_outbound("vless://u@r.com:443?security=reality&pbk=K&sni=r.com#z")
        self.assertEqual(o_real["streamSettings"]["realitySettings"]["fingerprint"], "chrome")

    def test_fp_priority_and_deduplication(self):
        chrome_link = "vless://uuid@srv.com:443?security=tls&fp=chrome&sni=srv.com#c"
        firefox_link = "vless://uuid@srv.com:443?security=tls&fp=firefox&sni=srv.com#f"
        safari_link = "vless://uuid@srv.com:443?security=tls&fp=safari&sni=srv.com#s"
        unknown_link = "vless://uuid@srv.com:443?security=tls&fp=randomized&sni=srv.com#r"
        nofp_link = "vless://uuid@srv.com:443?security=tls&sni=srv.com#n"

        self.assertEqual(tester.fp_priority(chrome_link), (0, 1))
        self.assertEqual(tester.fp_priority(firefox_link), (1, 1))
        self.assertEqual(tester.fp_priority(safari_link), (2, 1))
        self.assertGreater(tester.fp_priority(unknown_link), (2, 1))
        self.assertGreater(tester.fp_priority(nofp_link), (2, 1))

        reality_chrome = "vless://uuid@srv.com:443?security=reality&pbk=PK&sni=srv.com&fp=chrome#re"
        reality_ff = "vless://uuid@srv.com:443?security=reality&pbk=PK&sni=srv.com&fp=firefox#rf"
        reality_sf = "vless://uuid@srv.com:443?security=reality&pbk=PK&sni=srv.com&fp=safari#rs"
        self.assertEqual(tester.fp_priority(reality_chrome), (0, 0))
        self.assertEqual(tester.fp_priority(reality_ff), (1, 0))
        self.assertEqual(tester.fp_priority(reality_sf), (2, 0))

        self.assertEqual(tester.base_signature(chrome_link), tester.base_signature(firefox_link))
        self.assertEqual(tester.base_signature(chrome_link), tester.base_signature(nofp_link))

        other_link = "vless://uuid@other.com:443?security=tls&fp=firefox&sni=other.com#o"
        self.assertNotEqual(tester.base_signature(chrome_link), tester.base_signature(other_link))
        self.assertNotEqual(tester.base_signature(chrome_link), tester.base_signature(reality_chrome))

        # Reality IP vs Domain equivalence
        r_ip = (
            "vless://ad3f4a0a-a89f-498e-9869-a93c8fa185b1@91.107.179.0:10105"
            "?flow=xtls-rprx-vision&type=tcp&headerType=none&security=reality"
            "&fp=firefox&sni=play.google.com&pbk=PFC3JN1er1JE2vAemwRhNjewz8I4NUWP4XHf2Dza4Es"
            "&sid=12e321badd07906e#name1"
        )
        r_dom = (
            "vless://ad3f4a0a-a89f-498e-9869-a93c8fa185b1@germany1.xorsand.eu:10105"
            "?flow=xtls-rprx-vision&type=tcp&headerType=none&security=reality"
            "&fp=chrome&sni=play.google.com&pbk=PFC3JN1er1JE2vAemwRhNjewz8I4NUWP4XHf2Dza4Es"
            "&sid=12e321badd07906e#name2"
        )
        self.assertEqual(tester.base_signature(r_ip), tester.base_signature(r_dom))

        def _item(raw):
            return {"raw": raw, "name": "test"}

        res = tester.deduplicate_by_fp_priority([_item(r_ip), _item(r_dom)])
        self.assertEqual(len(res), 1)
        self.assertEqual(res[0]["raw"], r_dom)

        res_rev = tester.deduplicate_by_fp_priority([_item(r_dom), _item(r_ip)])
        self.assertEqual(len(res_rev), 1)
        self.assertEqual(res_rev[0]["raw"], r_dom)

        # Insertion order preserved across distinct servers
        mixed = [_item(other_link), _item(safari_link), _item(firefox_link)]
        res_mix = tester.deduplicate_by_fp_priority(mixed)
        self.assertEqual([r["raw"] for r in res_mix], [other_link, firefox_link])

    def test_vmess_fp_aware_dedup_signature(self):
        vm_cr = _vmess_link("chrome")
        vm_ff = _vmess_link("firefox")
        vm_no = _vmess_link(None)

        sig_cr = tester.dedup_signature(vm_cr)
        sig_ff = tester.dedup_signature(vm_ff)
        sig_no = tester.dedup_signature(vm_no)

        self.assertNotEqual(sig_cr, sig_ff)
        self.assertNotEqual(sig_cr, sig_no)
        self.assertEqual(sig_cr, tester.dedup_signature(_vmess_link("chrome")))
        self.assertEqual(tester.base_signature(vm_cr), tester.base_signature(vm_ff))
        self.assertEqual(tester.base_signature(vm_cr), tester.base_signature(vm_no))

        # Verify through load_local_configs (both passes + require_fingerprint)
        with tempfile.NamedTemporaryFile("w", delete=False, encoding="utf-8") as tmp:
            tmp.write(f"{vm_ff}\n{vm_cr}\n{vm_no}\n")
            tmp_path = tmp.name

        try:
            items, stats = tester.load_local_configs(tmp_path, require_fp=True)
            self.assertEqual(len(items), 1)
            winner_fp = json.loads(tester.b64_decode(items[0]["raw"][8:]))["fp"]
            self.assertEqual(winner_fp, "chrome")
            self.assertEqual(stats[0]["no_fp"], 1)
        finally:
            os.remove(tmp_path)


class TestLatencyStatisticsAndTrace(unittest.TestCase):
    def test_rank_index_p95(self):
        # n = 1 -> idx = min(0, int(0.95)) = 0
        self.assertEqual(tester.compute_p95([250.0]), 250.0)

        # n = 5 -> idx = min(4, int(4.75)) = 4 (largest element)
        self.assertEqual(tester.compute_p95([500, 100, 300, 200, 400]), 500.0)

        # n = 20 -> idx = min(19, int(19.0)) = 19 (20th element, 1000)
        vals20 = [float(i * 50) for i in range(1, 21)]
        self.assertEqual(tester.compute_p95(vals20), 1000.0)

        # n = 21 -> idx = min(20, int(19.95)) = 19 (NOT index 20!)
        vals21 = [float(i * 10) for i in range(1, 22)]
        self.assertEqual(tester.compute_p95(vals21), 200.0)

        # n = 100 -> idx = min(99, int(95.0)) = 95 (96th value = 96.0)
        vals100 = [float(i) for i in range(1, 101)]
        self.assertEqual(tester.compute_p95(vals100), 96.0)

    def test_median_p95_jitter_and_thresholds(self):
        stats = tester.compute_latency_stats(
            samples=[100.0, 200.0, 300.0, 400.0, 900.0],
            total_samples=5,
            min_success=3,
            max_latency_ms=5000,
            max_p95_ms=8000,
        )
        self.assertTrue(stats["passed"])
        self.assertEqual(stats["latency_samples_ok"], 5)
        self.assertEqual(stats["success_rate"], 1.0)
        self.assertEqual(stats["median"], 300.0)
        self.assertEqual(stats["ping"], 300.0)
        self.assertEqual(stats["p95"], 900.0)
        self.assertEqual(stats["jitter"], 600.0)

        # Reject when median > max_latency_ms
        high_med = tester.compute_latency_stats(
            samples=[5100.0, 5200.0, 5300.0],
            total_samples=5,
            min_success=3,
            max_latency_ms=5000,
            max_p95_ms=8000,
        )
        self.assertFalse(high_med["passed"])
        self.assertEqual(high_med["reject_reason"], "HIGH_LATENCY")

        # Reject when p95 > latency_max_p95_ms
        high_p95 = tester.compute_latency_stats(
            samples=[200.0, 250.0, 300.0, 400.0, 8500.0],
            total_samples=5,
            min_success=3,
            max_latency_ms=5000,
            max_p95_ms=8000,
        )
        self.assertFalse(high_p95["passed"])
        self.assertEqual(high_p95["reject_reason"], "UNSTABLE")

    def test_measure_latency_partial_success_and_dominant_trace(self):
        cfg = {
            "latency_samples": 5,
            "latency_min_success": 3,
            "latency_timeout_s": 5,
            "latency_interval_s": 0.1,
            "max_latency_ms": 5000,
            "latency_max_p95_ms": 8000,
        }

        # 3 of 5 succeed -> passes partial success; dominant loc=DE, ip=1.1.1.1
        responses = [
            (0, _trace_payload("DE", "1.1.1.1", 0.200)),
            (28, ""),
            (0, _trace_payload("US", "2.2.2.2", 0.350)),
            (7, ""),
            (0, _trace_payload("DE", "1.1.1.1", 0.500)),
        ]

        with mock.patch.object(tester, "curl_run", side_effect=responses) as m_curl, \
             mock.patch.object(tester.time, "sleep") as m_sleep:
            res = tester.measure_latency(28100, cfg)

        self.assertEqual(m_curl.call_count, 5)
        self.assertEqual(m_sleep.call_count, 4)
        self.assertTrue(res["passed"])
        self.assertEqual(res["latency_samples_ok"], 3)
        self.assertAlmostEqual(res["success_rate"], 0.6, places=4)
        self.assertEqual(res["median"], 350.0)
        self.assertEqual(res["ping"], 350.0)
        self.assertEqual(res["p95"], 500.0)
        self.assertEqual(res["jitter"], 150.0)
        self.assertEqual(res["dominant_loc"], "DE")
        self.assertEqual(res["dominant_ip"], "1.1.1.1")
        self.assertEqual(res["probe_timeouts"], 1)

        # 2 of 5 succeed (< min_success=3) -> rejected
        fail_responses = [
            (0, _trace_payload("DE", "1.1.1.1", 0.150)),
            (28, ""),
            (28, ""),
            (0, _trace_payload("DE", "1.1.1.1", 0.250)),
            (7, ""),
        ]
        with mock.patch.object(tester, "curl_run", side_effect=fail_responses), \
             mock.patch.object(tester.time, "sleep"):
            res_fail = tester.measure_latency(28100, cfg)

        self.assertFalse(res_fail["passed"])
        self.assertEqual(res_fail["reject_reason"], "PING_FAILURE")
        self.assertEqual(res_fail["latency_samples_ok"], 2)
        self.assertAlmostEqual(res_fail["success_rate"], 0.4, places=4)


class TestQualityScoreAndRanking(unittest.TestCase):
    def test_exact_quality_score_formula_and_battery_independence(self):
        # Exact values: median=500, p95=800, jitter=100, success_rate=1.0
        # 40/(1+1) + 25/(1+1) + 20/(1+1) + 15*1 = 20 + 12.5 + 10 + 15 = 57.5
        node = {
            "median_ping": 500.0,
            "p95_ping": 800.0,
            "jitter": 100.0,
            "success_rate": 1.0,
            "quality_ok": True,
        }
        self.assertEqual(tester.calculate_quality_score(node), 57.5)

        # Battery flag MUST NOT change quality score
        node_qfail = dict(node, quality_ok=False)
        self.assertEqual(
            tester.calculate_quality_score(node_qfail),
            tester.calculate_quality_score(node),
        )

        # Non-trivial rounding test
        # median=320, p95=610, jitter=290, success_rate=0.8
        expected = round(
            40.0 / (1.0 + 320.0 / 500.0)
            + 25.0 / (1.0 + 610.0 / 800.0)
            + 20.0 / (1.0 + 290.0 / 100.0)
            + 15.0 * 0.8,
            2,
        )
        score = tester.calculate_quality_score({
            "median": 320.0,
            "p95": 610.0,
            "jitter": 290.0,
            "success_rate": 0.8,
        })
        self.assertEqual(score, expected)

    def test_ranking_order_and_independent_groups(self):
        # Tie on score -> lower median_ping wins; tie on median_ping -> lower p95_ping wins
        nodes = [
            {"name": "low_score", "quality_score": 60.0, "median_ping": 100.0, "p95_ping": 120.0},
            {"name": "tie_high_p95", "quality_score": 80.0, "median_ping": 200.0, "p95_ping": 450.0},
            {"name": "tie_low_p95", "quality_score": 80.0, "median_ping": 200.0, "p95_ping": 300.0},
            {"name": "tie_low_med", "quality_score": 80.0, "median_ping": 150.0, "p95_ping": 500.0},
        ]
        ranked = tester.rank_results(nodes)
        self.assertEqual(
            [n["name"] for n in ranked],
            ["tie_low_med", "tie_low_p95", "tie_high_p95", "low_score"],
        )

        # Independent ranking of Gemini, Iran, and alive-only groups
        cfg = tester.get_settings({"allowed_countries": ["US", "DE"]})
        mixed = [
            {"name": "gem_b", "alive": True, "gemini": True, "quality_ok": True, "status": "PASS_GEMINI", "loc": "DE", "quality_score": 70.0, "median_ping": 300.0, "p95_ping": 500.0},
            {"name": "gem_a", "alive": True, "gemini": True, "quality_ok": True, "status": "PASS_GEMINI", "loc": "US", "quality_score": 85.0, "median_ping": 200.0, "p95_ping": 300.0},
            {"name": "ir_b", "alive": True, "gemini": False, "quality_ok": True, "status": "PASS_IRAN", "loc": "IR", "quality_score": 55.0, "median_ping": 400.0, "p95_ping": 700.0},
            {"name": "ir_a", "alive": True, "gemini": False, "quality_ok": True, "status": "PASS_IRAN", "loc": "IR", "quality_score": 90.0, "median_ping": 100.0, "p95_ping": 150.0},
            {"name": "alive_b", "alive": True, "gemini": False, "quality_ok": True, "status": "GEMINI_BLOCKED", "loc": "DE", "quality_score": 65.0, "median_ping": 250.0, "p95_ping": 400.0},
            {"name": "alive_a", "alive": True, "gemini": False, "quality_ok": True, "status": "GEMINI_BLOCKED", "loc": "US", "quality_score": 95.0, "median_ping": 80.0, "p95_ping": 100.0},
        ]
        gem, ir, alive_only = tester.categorize_and_rank_results(mixed, cfg)
        self.assertEqual([x["name"] for x in gem], ["gem_a", "gem_b"])
        self.assertEqual([x["name"] for x in ir], ["ir_a", "ir_b"])
        self.assertEqual([x["name"] for x in alive_only], ["alive_a", "alive_b"])


class TestGeminiParserAndRetry(unittest.TestCase):
    def test_multi_header_curl_parser(self):
        raw = (
            "HTTP/1.1 200 Connection established\r\n"
            "\r\n"
            "HTTP/1.1 100 Continue\r\n"
            "\r\n"
            "HTTP/2 302 \r\n"
            "Location: https://accounts.google.com/InteractiveLogin\r\n"
            "Content-Type: text/html\r\n"
            "\r\n"
            "<html><body>\r\n\r\nHTTP/1.1 500 Fake inside body\r\n\r\n</body></html>"
        )
        code, headers, body = tester.parse_curl_http_response(raw)
        self.assertEqual(code, "302")
        self.assertEqual(
            headers["location"],
            "https://accounts.google.com/InteractiveLogin",
        )
        self.assertIn("HTTP/1.1 500 Fake inside body", body)

    def test_google_geoip_and_redirect_helpers(self):
        for bad_c in ("RU", "IR", "CN", "KP", "CU", "SY", "BY"):
            self.assertIn(bad_c, tester.UNSUPPORTED_GEMINI_COUNTRIES)

        sample_us = 'window.WIZ_global_data={"cfb2h":"boq","vXmutd":"%.@.\\"US\\",\\"ZZ\\""}'
        self.assertEqual(tester.extract_google_loc(sample_us), "US")

        sample_ru = '{"vXmutd":"%.@.\\"RU\\",\\"ZZ\\""}'
        self.assertEqual(tester.extract_google_loc(sample_ru), "RU")

        self.assertTrue(tester.is_valid_gemini_redirect("https://accounts.google.com/InteractiveLogin"))
        self.assertTrue(tester.is_valid_gemini_redirect("https://consent.google.com/?continue=https://gemini.google.com"))
        self.assertTrue(tester.is_valid_gemini_redirect("https://www.google.com/sorry/index?continue=https://gemini.google.com/app"))
        self.assertFalse(tester.is_valid_gemini_redirect("https://support.google.com/gemini/answer/13594961"))
        self.assertFalse(tester.is_valid_gemini_redirect("https://unrelated-domain.com/path"))

    def test_retry_on_transient_http_and_transport_errors(self):
        cfg = {
            "gemini_retries": 2,
            "gemini_retry_delay_s": 0.5,
            "gemini_timeout_s": 6,
            "allowed_countries": {"US", "DE"},
        }
        good_html = (
            "HTTP/1.1 200 Connection established\r\n\r\n"
            "HTTP/2 200\r\ncontent-type: text/html\r\n\r\n"
            + '{"vXmutd":"%.@.\\"US\\",\\"ZZ\\""}'
            + ("A" * 3000)
        )

        for transient_code in ("429", "500", "502", "503", "504"):
            transient_resp = f"HTTP/2 {transient_code}\r\n\r\nTemporary error"
            with mock.patch.object(
                tester, "curl_run", side_effect=[(0, transient_resp), (0, good_html)]
            ) as m_curl, mock.patch.object(tester.time, "sleep") as m_sleep:
                ok, status, gloc = tester.gemini_check(28100, cfg)
            self.assertTrue(ok, f"Expected pass after retry for HTTP {transient_code}")
            self.assertEqual(status, "PASS_GEMINI")
            self.assertEqual(gloc, "US")
            self.assertEqual(m_curl.call_count, 2)
            m_sleep.assert_called_once_with(0.5)

        # Transient transport error (e.g., curl rc=28 timeout) -> retried
        with mock.patch.object(
            tester, "curl_run", side_effect=[(28, ""), (0, good_html)]
        ) as m_curl, mock.patch.object(tester.time, "sleep") as m_sleep:
            ok, status, gloc = tester.gemini_check(28100, cfg)
        self.assertTrue(ok)
        self.assertEqual(status, "PASS_GEMINI")
        self.assertEqual(m_curl.call_count, 2)
        m_sleep.assert_called_once_with(0.5)

        # Exhausted retries on 503 -> returns HTTP_503
        resp_503 = "HTTP/2 503\r\n\r\nUnavailable"
        with mock.patch.object(
            tester, "curl_run", return_value=(0, resp_503)
        ) as m_curl, mock.patch.object(tester.time, "sleep") as m_sleep:
            ok, status, _ = tester.gemini_check(28100, cfg)
        self.assertFalse(ok)
        self.assertEqual(status, "HTTP_503")
        self.assertEqual(m_curl.call_count, 3)
        self.assertEqual(m_sleep.call_count, 2)

    def test_no_retry_on_geoblock_or_definitive_redirect(self):
        cfg = {
            "gemini_retries": 3,
            "gemini_retry_delay_s": 1.0,
            "gemini_timeout_s": 6,
            "allowed_countries": {"US", "DE"},
        }

        # Geo-block by body text
        geoblock_body = (
            "HTTP/2 200\r\n\r\n"
            "Sorry, Gemini is not currently available in your country." + ("x" * 3000)
        )
        with mock.patch.object(
            tester, "curl_run", return_value=(0, geoblock_body)
        ) as m_curl, mock.patch.object(tester.time, "sleep") as m_sleep:
            ok, status, _ = tester.gemini_check(28100, cfg)
        self.assertFalse(ok)
        self.assertEqual(status, "GEMINI_BLOCKED")
        self.assertEqual(m_curl.call_count, 1)
        m_sleep.assert_not_called()

        # Geo-block by unsupported Google vXmutd country
        geoblock_loc = (
            "HTTP/2 200\r\n\r\n"
            + '{"vXmutd":"%.@.\\"RU\\",\\"ZZ\\""}'
            + ("x" * 3000)
        )
        with mock.patch.object(
            tester, "curl_run", return_value=(0, geoblock_loc)
        ) as m_curl, mock.patch.object(tester.time, "sleep") as m_sleep:
            ok, status, gloc = tester.gemini_check(28100, cfg)
        self.assertFalse(ok)
        self.assertEqual(status, "GEMINI_BLOCKED")
        self.assertEqual(gloc, "RU")
        self.assertEqual(m_curl.call_count, 1)
        m_sleep.assert_not_called()

        # Definitive blocked redirect (support.google.com)
        bad_redir = (
            "HTTP/1.1 200 Connection established\r\n\r\n"
            "HTTP/2 302\r\nLocation: https://support.google.com/gemini/answer/13594961\r\n\r\n"
        )
        with mock.patch.object(
            tester, "curl_run", return_value=(0, bad_redir)
        ) as m_curl, mock.patch.object(tester.time, "sleep") as m_sleep:
            ok, status, _ = tester.gemini_check(28100, cfg)
        self.assertFalse(ok)
        self.assertEqual(status, "GEMINI_BLOCKED")
        self.assertEqual(m_curl.call_count, 1)
        m_sleep.assert_not_called()

        # Definitive allowed redirect (accounts.google.com) -> immediate PASS, no retry
        ok_redir = (
            "HTTP/2 302\r\nLocation: https://accounts.google.com/ServiceLogin\r\n\r\n"
        )
        with mock.patch.object(
            tester, "curl_run", return_value=(0, ok_redir)
        ) as m_curl, mock.patch.object(tester.time, "sleep") as m_sleep:
            ok, status, _ = tester.gemini_check(28100, cfg)
        self.assertTrue(ok)
        self.assertEqual(status, "PASS_GEMINI")
        self.assertEqual(m_curl.call_count, 1)
        m_sleep.assert_not_called()


class TestSettingsAliasesAndCompatibility(unittest.TestCase):
    def test_canonical_and_legacy_aliases_and_defaults(self):
        # Defaults
        default_cfg = tester.get_settings({})
        self.assertEqual(default_cfg["latency_max_p95_ms"], 8000.0)
        self.assertTrue(default_cfg["require_fingerprint"])
        self.assertFalse(default_cfg["include_alive_no_gemini"])
        self.assertEqual(default_cfg["runtime_budget_min"], 90.0)

        # Legacy aliases fallback
        legacy_cfg = tester.get_settings({
            "ping_samples": 7,
            "ping_min_success": 4,
            "ping_sample_timeout_s": 6.5,
            "ping_interval_s": 0.4,
            "ping_p95_max_ms": 6500,
            "gemini_retry": 3,
            "gemini_retry_delay_s": 2.5,
        })
        self.assertEqual(legacy_cfg["latency_samples"], 7)
        self.assertEqual(legacy_cfg["latency_min_success"], 4)
        self.assertEqual(legacy_cfg["latency_timeout_s"], 6.5)
        self.assertEqual(legacy_cfg["latency_interval_s"], 0.4)
        self.assertEqual(legacy_cfg["latency_max_p95_ms"], 6500.0)
        self.assertEqual(legacy_cfg["gemini_retries"], 3)
        self.assertEqual(legacy_cfg["gemini_retry_delay_s"], 2.5)

        # Canonical keys take precedence over legacy aliases
        both_cfg = tester.get_settings({
            "latency_samples": 5,
            "ping_samples": 9,
            "latency_min_success": 3,
            "ping_min_success": 8,
            "latency_timeout_s": 4.0,
            "ping_sample_timeout_s": 9.0,
            "latency_interval_s": 0.2,
            "ping_interval_s": 1.0,
            "latency_max_p95_ms": 7000,
            "ping_p95_max_ms": 9999,
            "gemini_retries": 2,
            "gemini_retry": 5,
        })
        self.assertEqual(both_cfg["latency_samples"], 5)
        self.assertEqual(both_cfg["latency_min_success"], 3)
        self.assertEqual(both_cfg["latency_timeout_s"], 4.0)
        self.assertEqual(both_cfg["latency_interval_s"], 0.2)
        self.assertEqual(both_cfg["latency_max_p95_ms"], 7000.0)
        self.assertEqual(both_cfg["gemini_retries"], 2)

        # CLI args override workers and max_configs
        args = argparse.Namespace(workers=8, max_configs=150)
        cli_cfg = tester.get_settings({"workers": 16, "max_configs": 20000}, args)
        self.assertEqual(cli_cfg["workers"], 8)
        self.assertEqual(cli_cfg["max_configs"], 150)

    def test_real_settings_json_compatibility(self):
        settings_path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "settings.json"
        )
        if not os.path.isfile(settings_path):
            self.skipTest("settings.json not present in working directory")

        raw = tester.load_settings(settings_path)
        cfg = tester.get_settings(raw)
        self.assertEqual(cfg["latency_samples"], raw["latency_samples"])
        self.assertEqual(cfg["latency_min_success"], raw["latency_min_success"])
        self.assertEqual(cfg["latency_timeout_s"], raw["latency_timeout_s"])
        self.assertEqual(cfg["latency_interval_s"], raw["latency_interval_s"])
        self.assertEqual(cfg["latency_max_p95_ms"], 8000.0)
        self.assertEqual(cfg["gemini_retries"], raw["gemini_retries"])
        self.assertEqual(cfg["gemini_retry_delay_s"], raw["gemini_retry_delay_s"])
        self.assertTrue(cfg["require_fingerprint"])
        self.assertFalse(cfg["include_alive_no_gemini"])


class TestIranEligibilityAndGreyNoise(unittest.TestCase):
    def test_greynoise_filter_function(self):
        item_susp = {"raw": "vless://u@15.204.97.197:443#susp1", "ip": "15.204.97.197", "name": "susp1"}
        item_clean = {"raw": "vless://u@51.77.217.70:2053#fr", "ip": "51.77.217.70", "name": "fr"}
        item_noise = {"raw": "vless://u@107.173.237.146:443#us_noise", "ip": "107.173.237.146", "name": "us_noise"}
        item_mal = {"raw": "trojan://p@6.6.6.6:443#mal", "ip": "6.6.6.6", "name": "mal"}

        self.assertIn("15.204.97.197", tester.extract_candidate_ips(item_susp))

        mock_db = {
            "15.204.97.197": "suspicious",
            "6.6.6.6": "malicious",
            "51.77.217.70": "clean",
            "107.173.237.146": "unknown",
        }
        with mock.patch.object(
            tester,
            "query_greynoise_classification",
            side_effect=lambda ip, timeout=4: mock_db.get(ip, "clean"),
        ):
            kept, excluded = tester.filter_candidates_by_greynoise(
                [item_susp, item_clean, item_noise, item_mal],
                {"suspicious", "malicious"},
            )

        self.assertEqual([k["name"] for k in kept], ["fr", "us_noise"])
        self.assertEqual([x["name"] for x in excluded], ["susp1", "mal"])
        self.assertEqual(excluded[0]["greynoise_class"], "suspicious")
        self.assertEqual(excluded[1]["greynoise_class"], "malicious")

    def test_iran_eligibility_quality_greynoise_and_include_alive_false(self):
        cfg = tester.get_settings({
            "include_alive_no_gemini": False,
            "require_fingerprint": True,
            "greynoise_filter": True,
            "greynoise_block_classifications": ["suspicious", "malicious"],
            "allowed_countries": ["US", "DE"],
        })

        results = [
            {
                "raw": "vless://u@1.1.1.1:443?security=tls&fp=chrome#gem",
                "name": "gem",
                "loc": "US",
                "ip": "1.1.1.1",
                "alive": True,
                "gemini": True,
                "quality_ok": True,
                "status": "PASS_GEMINI",
                "quality_score": 82.0,
                "median_ping": 200.0,
                "p95_ping": 300.0,
            },
            {
                "raw": "vless://u@5.5.5.5:443?security=tls&fp=chrome#ir_clean",
                "name": "ir_clean",
                "loc": "IR",
                "ip": "5.5.5.5",
                "alive": True,
                "gemini": False,
                "quality_ok": True,
                "status": "PASS_IRAN",
                "quality_score": 78.0,
                "median_ping": 120.0,
                "p95_ping": 180.0,
            },
            {
                "raw": "vless://u@6.6.6.6:443?security=tls&fp=chrome#ir_bad_gn",
                "name": "ir_bad_gn",
                "loc": "IR",
                "ip": "6.6.6.6",
                "alive": True,
                "gemini": False,
                "quality_ok": True,
                "status": "PASS_IRAN",
                "quality_score": 85.0,
                "median_ping": 100.0,
                "p95_ping": 140.0,
            },
            {
                "raw": "vless://u@7.7.7.7:443?security=tls&fp=chrome#ir_qfail",
                "name": "ir_qfail",
                "loc": "IR",
                "ip": "7.7.7.7",
                "alive": True,
                "gemini": False,
                "quality_ok": False,
                "status": "IRAN_QFAIL",
                "quality_score": 90.0,
                "median_ping": 90.0,
                "p95_ping": 110.0,
            },
            {
                "raw": "vless://u@8.8.8.8:443?security=tls&fp=chrome#de_alive_only",
                "name": "de_alive_only",
                "loc": "DE",
                "ip": "8.8.8.8",
                "alive": True,
                "gemini": False,
                "quality_ok": True,
                "status": "GEMINI_BLOCKED",
                "quality_score": 88.0,
                "median_ping": 110.0,
                "p95_ping": 150.0,
            },
        ]

        gemini_ok, iran_ok, alive_only = tester.categorize_and_rank_results(results, cfg)
        # ir_qfail must be excluded at categorization
        self.assertEqual([n["name"] for n in iran_ok], ["ir_bad_gn", "ir_clean"])

        gn_db = {
            "1.1.1.1": "clean",
            "5.5.5.5": "clean",
            "6.6.6.6": "malicious",
            "8.8.8.8": "clean",
        }
        with mock.patch.object(
            tester,
            "query_greynoise_classification",
            side_effect=lambda ip, timeout=4: gn_db.get(ip, "clean"),
        ):
            gemini_ok, iran_ok, alive_only, gn_excl = tester.apply_greynoise_to_groups(
                gemini_ok, iran_ok, alive_only, cfg
            )

        # GreyNoise MUST exclude ir_bad_gn
        self.assertEqual([n["name"] for n in iran_ok], ["ir_clean"])
        self.assertEqual([n["name"] for n in gn_excl], ["ir_bad_gn"])

        # Final subscription keeps ir_clean even with include_alive_no_gemini=False,
        # while excluding de_alive_only.
        links = tester.build_final_subscription(gemini_ok, iran_ok, alive_only, cfg)
        self.assertEqual(len(links), 2)
        self.assertTrue(any("1.1.1.1" in link for link in links))
        self.assertTrue(any("5.5.5.5" in link for link in links))
        self.assertFalse(any("8.8.8.8" in link for link in links))

    def test_test_config_iran_quality_battery_end_to_end(self):
        cfg = tester.get_settings({
            "latency_samples": 3,
            "latency_min_success": 2,
            "latency_interval_s": 0.0,
            "quality_test": True,
            "include_alive_no_gemini": False,
        })
        item = {
            "raw": "vless://uuid@5.5.5.5:443?security=tls&fp=chrome&sni=example.com#iran1",
            "sub": "local:test",
            "name": "iran1",
        }
        fake_proc = mock.MagicMock()

        with tempfile.TemporaryDirectory() as workdir:
            # Case 1: Iran node passes quality battery -> PASS_IRAN
            with mock.patch.object(tester, "start_xray", return_value=fake_proc), \
                 mock.patch.object(
                     tester,
                     "curl_run",
                     return_value=(0, _trace_payload("IR", "5.5.5.5", 0.120)),
                 ), \
                 mock.patch.object(tester, "quality_battery", return_value=(True, "")) as m_qb:
                res_ok = tester.test_config("xray", item, cfg, workdir)
            self.assertEqual(res_ok["status"], "PASS_IRAN")
            self.assertTrue(res_ok["alive"])
            self.assertTrue(res_ok["quality_ok"])
            self.assertEqual(res_ok["loc"], "IR")
            self.assertGreater(res_ok["quality_score"], 0.0)
            m_qb.assert_called_once()

            # Case 2: Iran node fails quality battery -> IRAN_QFAIL
            with mock.patch.object(tester, "start_xray", return_value=fake_proc), \
                 mock.patch.object(
                     tester,
                     "curl_run",
                     return_value=(0, _trace_payload("IR", "5.5.5.5", 0.120)),
                 ), \
                 mock.patch.object(tester, "quality_battery", return_value=(False, "dl")):
                res_fail = tester.test_config("xray", item, cfg, workdir)
            self.assertEqual(res_fail["status"], "IRAN_QFAIL")
            self.assertFalse(res_fail["quality_ok"])
            self.assertEqual(res_fail["q_fail"], "dl")


class TestReadinessAndRuntimeScheduling(unittest.TestCase):
    def test_wait_for_port_succeeds_after_retries(self):
        fake_sock = mock.MagicMock()
        fake_sock.__enter__.return_value = fake_sock
        side_effects = [OSError("refused"), OSError("refused"), fake_sock]

        with mock.patch.object(
            tester.socket, "create_connection", side_effect=side_effects
        ) as m_conn, mock.patch.object(tester.time, "sleep") as m_sleep:
            ready = tester.wait_for_port(28100, timeout=2.0, poll_interval=0.05)

        self.assertTrue(ready)
        self.assertEqual(m_conn.call_count, 3)
        self.assertEqual(m_sleep.call_count, 2)

    def test_wait_for_port_timeout_and_early_process_exit(self):
        # Timeout case with mocked monotonic clock
        clock = iter([0.0, 0.1, 0.2, 0.4, 0.6, 1.1])
        with mock.patch.object(tester.time, "monotonic", side_effect=lambda: next(clock, 2.0)), \
             mock.patch.object(tester.socket, "create_connection", side_effect=OSError("refused")), \
             mock.patch.object(tester.time, "sleep"):
            ready = tester.wait_for_port(28100, timeout=1.0, poll_interval=0.1)
        self.assertFalse(ready)

        # Early process exit fails immediately without calling create_connection
        dead_proc = mock.MagicMock()
        dead_proc.poll.return_value = 1
        with mock.patch.object(tester.socket, "create_connection") as m_conn:
            ready_dead = tester.wait_for_port(28100, timeout=2.0, proc=dead_proc)
        self.assertFalse(ready_dead)
        m_conn.assert_not_called()

    def test_start_xray_kills_process_when_port_not_ready(self):
        fake_proc = mock.MagicMock()
        with mock.patch.object(tester.subprocess, "Popen", return_value=fake_proc), \
             mock.patch.object(tester, "wait_for_port", return_value=False):
            with self.assertRaises(RuntimeError) as ctx:
                tester.start_xray("xray", "cfg.json", 28100, timeout=1.0)
        self.assertIn("XRAY_PORT_NOT_READY", str(ctx.exception))
        fake_proc.kill.assert_called_once()

    def test_bounded_scheduling_concurrency_and_deadline(self):
        active = [0]
        peak = [0]
        lock = threading.Lock()

        def worker_fn(item):
            with lock:
                active[0] += 1
                peak[0] = max(peak[0], active[0])
            time.sleep(0.02)
            with lock:
                active[0] -= 1
            return {"name": item["name"], "alive": True, "status": "PASS_GEMINI"}

        items = [{"name": f"n{i}"} for i in range(12)]
        results, sched = tester.run_bounded_tests(
            items=items,
            test_fn=worker_fn,
            max_workers=3,
            deadline=time.monotonic() + 5.0,
            poll_timeout=0.05,
        )
        self.assertEqual(len(results), 12)
        self.assertLessEqual(peak[0], 3)
        self.assertFalse(sched["budget_exhausted"])
        self.assertEqual(sched["unsubmitted"], 0)

        # Already-expired deadline must not submit any tasks
        calls = []
        results_exp, sched_exp = tester.run_bounded_tests(
            items=items,
            test_fn=lambda it: calls.append(it),
            max_workers=3,
            deadline=time.monotonic() - 1.0,
            poll_timeout=0.05,
            shutdown_grace_s=0.0,
        )
        self.assertEqual(len(calls), 0)
        self.assertEqual(len(results_exp), 0)
        self.assertTrue(sched_exp["budget_exhausted"])
        self.assertEqual(sched_exp["unsubmitted"], 12)


class TestReporting(unittest.TestCase):
    def test_write_report_contains_required_metrics_and_columns(self):
        cfg = tester.get_settings({"runtime_budget_min": 90, "allowed_countries": ["US", "DE"]})
        gemini_nodes = [{
            "loc": "US",
            "name": "us1",
            "quality_score": 84.25,
            "ping": 150.0,
            "median": 150.0,
            "median_ping": 150.0,
            "p95": 210.0,
            "p95_ping": 210.0,
            "jitter": 60.0,
            "success_rate": 1.0,
            "alive": True,
            "gemini": True,
            "quality_ok": True,
            "status": "PASS_GEMINI",
        }]
        sub_stats = [{
            "url": "https://raw.githubusercontent.com/user/repo/main/sub.txt",
            "fetched": 100,
            "unique": 80,
            "alive": 10,
            "gemini": 1,
        }]
        summary = tester.build_summary(
            results=gemini_nodes,
            gn_excluded=[],
            final_links=["vless://u@1.1.1.1:443#US"],
            gemini_ok=gemini_nodes,
            iran_ok=[],
            alive_only=[],
            cfg=cfg,
            sched_stats={"cancelled": 2, "unsubmitted": 5, "in_flight_timeout": 1, "budget_exhausted": False},
            started_mono=time.monotonic() - 60.0,
        )

        with tempfile.TemporaryDirectory() as tmpdir:
            report_path = os.path.join(tmpdir, "REPORT.md")
            tester.write_report(
                report_path,
                sub_stats,
                summary,
                gemini_nodes,
                time.time() - 60.0,
                "Github-Gemini",
            )
            with open(report_path, "r", encoding="utf-8") as f:
                md = f.read()

        for expected_fragment in (
            "Runtime Budget:",
            "Tested: 1",
            "Alive: 1",
            "Allowed country: 1",
            "Gemini pass: 1",
            "Quality fail: 0",
            "GreyNoise reject: 0",
            "Timeouts: 1",
            "Cancelled: 2",
            "Final subscription: 1",
            "| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |",
            "| Subscription | Fetched | Unique | Alive | Gemini |",
            "84.25",
            "150.0",
        ):
            self.assertIn(expected_fragment, md)


if __name__ == "__main__":
    unittest.main(verbosity=2)
