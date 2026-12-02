#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Unit tests for Github-Gemini Subscription Builder (tester.py v2.2).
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
import urllib.error
from unittest import mock

import tester

VALID_PBK = "PFC3JN1er1JE2vAemwRhNjewz8I4NUWP4XHf2Dza4Es"


def _vmess_link(
    fp=None,
    add="s.com",
    port="443",
    uid="uid",
    tls="tls",
    net="tcp",
    path="/",
    host="",
    sni="",
    allow_insecure=None,
):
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
    if sni:
        obj["sni"] = sni
    if fp:
        obj["fp"] = fp
    if allow_insecure is not None:
        obj["allowInsecure"] = allow_insecure
    return "vmess://" + base64.b64encode(
        json.dumps(obj).encode("utf-8")
    ).decode("ascii")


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

        # vless xhttp / splithttp
        o_xh = tester.link_outbound(
            "vless://uuid@x.example.com:443?security=tls&type=splithttp&host=x.example.com&path=%2Fxh&mode=auto#x"
        )
        self.assertEqual(o_xh["streamSettings"]["network"], "xhttp")
        self.assertEqual(
            o_xh["streamSettings"]["xhttpSettings"],
            {"path": "/xh", "host": "x.example.com", "mode": "auto"},
        )

        # vmess h2
        vm = _vmess_link(
            add="vh2.com",
            port="443",
            uid="x",
            net="h2",
            path="/vm",
            host="vh2.com",
            tls="tls",
        )
        o2 = tester.link_outbound(vm)
        self.assertEqual(o2["streamSettings"]["network"], "http")
        self.assertEqual(o2["streamSettings"]["httpSettings"]["path"], "/vm")

        # trojan h2 and grpc
        o3 = tester.link_outbound(
            "trojan://pw@th2.com:443?security=tls&sni=th2.com&type=h2&host=th2.com&path=%2Ft#t"
        )
        self.assertEqual(o3["streamSettings"]["network"], "http")
        self.assertIn("host", o3["streamSettings"]["httpSettings"])

        o3_grpc = tester.link_outbound(
            "trojan://pw@tg.com:443?security=tls&sni=tg.com&type=grpc&serviceName=tsvc#t"
        )
        self.assertEqual(o3_grpc["streamSettings"]["network"], "grpc")
        self.assertEqual(
            o3_grpc["streamSettings"]["grpcSettings"]["serviceName"], "tsvc"
        )

        # ss removed
        self.assertNotIn("ss://", tester.SCHEMES)
        self.assertIsNone(
            tester.link_outbound("ss://YWVzLTI1Ni1nY206cGFzcw==@1.2.3.4:443#x")
        )
        links = tester.content_to_links(
            "ss://abc@1.2.3.4:443#x\nvless://u@2.3.4.5:443?security=tls#y"
        )
        self.assertEqual(links, ["vless://u@2.3.4.5:443?security=tls#y"])

        # ws / grpc with valid reality pbk
        o4 = tester.link_outbound(
            "vless://u@w.com:443?security=tls&type=ws&host=w.com&path=%2Fws#z"
        )
        self.assertEqual(o4["streamSettings"]["wsSettings"]["path"], "/ws")
        o5 = tester.link_outbound(
            f"vless://u@g.com:443?security=reality&type=grpc&serviceName=svc&pbk={VALID_PBK}&sid=1&fp=chrome&sni=g.com#z"
        )
        self.assertEqual(
            o5["streamSettings"]["grpcSettings"]["serviceName"], "svc"
        )

    def test_allow_insecure_fidelity_and_prevalidation(self):
        # Default allowInsecure MUST be False unless link explicitly sets it
        o_strict = tester.link_outbound(
            "vless://u@t.com:443?security=tls&sni=t.com&fp=chrome#strict"
        )
        self.assertFalse(o_strict["streamSettings"]["tlsSettings"]["allowInsecure"])

        o_link_ins = tester.link_outbound(
            "vless://u@t.com:443?security=tls&sni=t.com&fp=chrome&allowInsecure=1#ins"
        )
        self.assertTrue(o_link_ins["streamSettings"]["tlsSettings"]["allowInsecure"])

        # Explicit override=True forces allowInsecure=True
        o_override = tester.link_outbound(
            "vless://u@t.com:443?security=tls&sni=t.com&fp=chrome#strict",
            allow_insecure_override=True,
        )
        self.assertTrue(o_override["streamSettings"]["tlsSettings"]["allowInsecure"])

        # VMess and Trojan default allowInsecure=False
        o_vm = tester.link_outbound(_vmess_link(fp="chrome"))
        self.assertFalse(o_vm["streamSettings"]["tlsSettings"]["allowInsecure"])
        o_vm_ins = tester.link_outbound(_vmess_link(fp="chrome", allow_insecure=True))
        self.assertTrue(o_vm_ins["streamSettings"]["tlsSettings"]["allowInsecure"])

        o_tr = tester.link_outbound(
            "trojan://pw@t.com:443?security=tls&sni=t.com&fp=chrome#t"
        )
        self.assertFalse(o_tr["streamSettings"]["tlsSettings"]["allowInsecure"])

        # Pre-validation rejects broken configs before launching Xray
        self.assertIsNone(
            tester.link_outbound("vless://u@t.com:0?security=tls&sni=t.com#badport")
        )
        self.assertIsNone(
            tester.link_outbound("vless://u@t.com:70000?security=tls&sni=t.com#badport")
        )
        self.assertIsNone(
            tester.link_outbound("vless://u@t.com:443?security=reality&pbk=short&sni=t.com#badpbk")
        )
        self.assertIsNone(
            tester.link_outbound("vless://u@t.com:443?security=tls&type=ws&flow=xtls-rprx-vision#badflow")
        )
        self.assertIsNone(
            tester.link_outbound("vless://u@t.com:443?security=tls&type=quic#quic")
        )

    def test_fingerprint_gate_and_faithful_tls_outbound(self):
        self.assertTrue(
            tester.link_has_fp(f"vless://u@a.com:443?security=reality&pbk={VALID_PBK}&sni=a.com#r")
        )
        self.assertTrue(
            tester.link_has_fp("vless://u@a.com:443?security=tls&fp=chrome&sni=a.com#t")
        )
        self.assertFalse(
            tester.link_has_fp("vless://u@a.com:443?security=tls&sni=a.com#t")
        )
        self.assertFalse(
            tester.link_has_fp("vless://u@a.com:443?type=tcp#plain")
        )
        self.assertTrue(
            tester.link_has_fp("trojan://pw@a.com:443?security=tls&fp=firefox&sni=a.com#t")
        )
        self.assertFalse(
            tester.link_has_fp("trojan://pw@a.com:443?security=tls&sni=a.com#t")
        )
        self.assertTrue(tester.link_has_fp(_vmess_link(fp="chrome")))
        self.assertFalse(tester.link_has_fp(_vmess_link(fp=None)))

        o_nofp = tester.link_outbound("vless://u@t.com:443?security=tls&sni=t.com#z")
        self.assertNotIn("fingerprint", o_nofp["streamSettings"]["tlsSettings"])

        o_safari = tester.link_outbound(
            "vless://u@t.com:443?security=tls&fp=safari&sni=t.com#z"
        )
        self.assertEqual(
            o_safari["streamSettings"]["tlsSettings"]["fingerprint"], "safari"
        )

        o_real = tester.link_outbound(
            f"vless://u@r.com:443?security=reality&pbk={VALID_PBK}&sni=r.com#z"
        )
        self.assertEqual(
            o_real["streamSettings"]["realitySettings"]["fingerprint"], "chrome"
        )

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

        reality_chrome = f"vless://uuid@srv.com:443?security=reality&pbk={VALID_PBK}&sni=srv.com&fp=chrome#re"
        reality_ff = f"vless://uuid@srv.com:443?security=reality&pbk={VALID_PBK}&sni=srv.com&fp=firefox#rf"
        reality_sf = f"vless://uuid@srv.com:443?security=reality&pbk={VALID_PBK}&sni=srv.com&fp=safari#rs"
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
            f"vless://ad3f4a0a-a89f-498e-9869-a93c8fa185b1@91.107.179.0:10105"
            f"?flow=xtls-rprx-vision&type=tcp&headerType=none&security=reality"
            f"&fp=firefox&sni=play.google.com&pbk={VALID_PBK}&sid=12e321badd07906e#name1"
        )
        r_dom = (
            f"vless://ad3f4a0a-a89f-498e-9869-a93c8fa185b1@germany1.xorsand.eu:10105"
            f"?flow=xtls-rprx-vision&type=tcp&headerType=none&security=reality"
            f"&fp=chrome&sni=play.google.com&pbk={VALID_PBK}&sid=12e321badd07906e#name2"
        )
        self.assertEqual(tester.base_signature(r_ip), tester.base_signature(r_dom))

        def _item(raw):
            return {"raw": raw, "name": "test"}

        res = tester.deduplicate_by_fp_priority([_item(r_ip), _item(r_dom)])
        self.assertEqual(len(res), 1)
        self.assertEqual(res[0]["raw"], r_dom)

        mixed = [_item(other_link), _item(safari_link), _item(firefox_link)]
        res_mix = tester.deduplicate_by_fp_priority(mixed)
        self.assertEqual([r["raw"] for r in res_mix], [other_link, firefox_link])

    def test_vmess_fp_aware_and_cdn_host_path_dedup(self):
        vm_cr = _vmess_link("chrome", net="ws", host="cdn1.com", path="/a")
        vm_ff = _vmess_link("firefox", net="ws", host="cdn1.com", path="/a")
        vm_no = _vmess_link(None, net="ws", host="cdn1.com", path="/a")
        vm_other_cdn = _vmess_link("chrome", net="ws", host="cdn2.com", path="/b")

        self.assertNotEqual(tester.dedup_signature(vm_cr), tester.dedup_signature(vm_ff))
        self.assertNotEqual(tester.dedup_signature(vm_cr), tester.dedup_signature(vm_no))
        self.assertEqual(tester.base_signature(vm_cr), tester.base_signature(vm_ff))
        self.assertEqual(tester.base_signature(vm_cr), tester.base_signature(vm_no))
        # Different CDN host/path MUST NOT collide
        self.assertNotEqual(
            tester.base_signature(vm_cr), tester.base_signature(vm_other_cdn)
        )

        with tempfile.NamedTemporaryFile("w", delete=False, encoding="utf-8") as tmp:
            tmp.write(f"{vm_ff}\n{vm_cr}\n{vm_no}\n{vm_other_cdn}\n")
            tmp_path = tmp.name

        try:
            items, stats = tester.load_local_configs(tmp_path, require_fp=True)
            self.assertEqual(len(items), 2)
            fps = [
                json.loads(tester.b64_decode(it["raw"][8:]))["fp"]
                for it in items
            ]
            self.assertEqual(fps, ["chrome", "chrome"])
            self.assertEqual(stats[0]["no_fp"], 1)
        finally:
            os.remove(tmp_path)


class TestLatencyStatisticsAndTrace(unittest.TestCase):
    def test_rank_index_p95(self):
        self.assertEqual(tester.compute_p95([250.0]), 250.0)
        self.assertEqual(tester.compute_p95([500, 100, 300, 200, 400]), 500.0)
        vals20 = [float(i * 50) for i in range(1, 21)]
        self.assertEqual(tester.compute_p95(vals20), 1000.0)
        vals21 = [float(i * 10) for i in range(1, 22)]
        self.assertEqual(tester.compute_p95(vals21), 200.0)
        vals100 = [float(i) for i in range(1, 101)]
        self.assertEqual(tester.compute_p95(vals100), 96.0)

    def test_median_p95_jitter_and_thresholds(self):
        stats = tester.compute_latency_stats(
            samples=[100.0, 200.0, 300.0, 400.0, 900.0],
            total_samples=5,
            min_success=3,
            max_latency_ms=5000,
            max_p95_ms=8000,
            max_jitter_ms=1000,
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

        # Reject when jitter > max_jitter_ms
        high_jit = tester.compute_latency_stats(
            samples=[200.0, 250.0, 300.0, 400.0, 1500.0],
            total_samples=5,
            min_success=3,
            max_latency_ms=5000,
            max_p95_ms=8000,
            max_jitter_ms=1000,
        )
        self.assertFalse(high_jit["passed"])
        self.assertEqual(high_jit["reject_reason"], "HIGH_JITTER")

    def test_measure_latency_partial_success_fail_fast_and_dominant_trace(self):
        cfg = {
            "latency_samples": 5,
            "latency_min_success": 3,
            "latency_timeout_s": 5,
            "latency_interval_s": 0.1,
            "max_latency_ms": 5000,
            "latency_max_p95_ms": 8000,
            "max_jitter_ms": 1000,
            "fail_fast_latency": True,
        }

        # 3 of 5 succeed -> passes; dominant loc=DE, ip=1.1.1.1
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

        # Fail-fast: first 3 probes time out -> stops immediately after 3 probes!
        timeout_responses = [(28, ""), (28, ""), (28, ""), (28, ""), (28, "")]
        with mock.patch.object(
            tester, "curl_run", side_effect=timeout_responses
        ) as m_curl_ff, mock.patch.object(tester.time, "sleep"):
            res_ff = tester.measure_latency(28100, cfg)

        self.assertFalse(res_ff["passed"])
        self.assertEqual(res_ff["reject_reason"], "PING_TIMEOUT")
        self.assertEqual(m_curl_ff.call_count, 3)
        self.assertEqual(res_ff["probes_run"], 3)
        self.assertEqual(res_ff["latency_samples_ok"], 0)
        self.assertEqual(res_ff["success_rate"], 0.0)

        # Connection errors (not timeouts) -> PING_CONN_ERROR
        conn_responses = [(7, ""), (35, ""), (56, "")]
        with mock.patch.object(
            tester, "curl_run", side_effect=conn_responses
        ), mock.patch.object(tester.time, "sleep"):
            res_conn = tester.measure_latency(28100, cfg)

        self.assertFalse(res_conn["passed"])
        self.assertEqual(res_conn["reject_reason"], "PING_CONN_ERROR")


class TestQualityScoreRankingAndRefinement(unittest.TestCase):
    def test_exact_quality_score_formula_and_battery_independence(self):
        node = {
            "median_ping": 500.0,
            "p95_ping": 800.0,
            "jitter": 100.0,
            "success_rate": 1.0,
            "quality_ok": True,
        }
        self.assertEqual(tester.calculate_quality_score(node), 57.5)

        node_qfail = dict(node, quality_ok=False)
        self.assertEqual(
            tester.calculate_quality_score(node_qfail),
            tester.calculate_quality_score(node),
        )

        expected = round(
            40.0 / (1.0 + 320.0 / 500.0)
            + 25.0 / (1.0 + 610.0 / 800.0)
            + 20.0 / (1.0 + 290.0 / 100.0)
            + 15.0 * 0.8,
            2,
        )
        self.assertEqual(
            tester.calculate_quality_score({
                "median": 320.0,
                "p95": 610.0,
                "jitter": 290.0,
                "success_rate": 0.8,
            }),
            expected,
        )

    def test_ranking_and_refinement_score_and_egress_ip_dedup(self):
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

        # Refine: drops score < 40 from Gemini, keeps Iran, deduplicates shared egress IP
        cfg = tester.get_settings({"min_quality_score": 40.0, "dedup_egress_ip": True})
        gem = [
            {"name": "g_best", "ip": "1.1.1.1", "quality_score": 85.0},
            {"name": "g_dup_ip", "ip": "1.1.1.1", "quality_score": 70.0},
            {"name": "g_low", "ip": "2.2.2.2", "quality_score": 32.0},
            {"name": "g_good2", "ip": "3.3.3.3", "quality_score": 55.0},
        ]
        ir = [
            {"name": "ir_low_kept", "ip": "5.5.5.5", "quality_score": 30.0},
            {"name": "ir_dup", "ip": "5.5.5.5", "quality_score": 25.0},
        ]
        gem2, ir2, _, rstats = tester.refine_ranked_groups(gem, ir, [], cfg)
        self.assertEqual([x["name"] for x in gem2], ["g_best", "g_good2"])
        self.assertEqual([x["name"] for x in ir2], ["ir_low_kept"])
        self.assertEqual(rstats["low_score_rejects"], 1)
        self.assertEqual(rstats["egress_ip_dedup"], 2)


class TestQualityBattery(unittest.TestCase):
    def _qcfg(self):
        return {
            "enabled": True,
            "ka_requests": 4,
            "ka_req_timeout": 2,
            "ka_spread": 5.0,
            "dl_bytes": 1000,
            "dl_min_bps": 100,
            "dl_stall": 3,
            "dl_max": 10,
            "up_bytes": 64,
            "up_max": 10,
        }

    def test_quality_battery_pass_and_all_failure_modes(self):
        q = self._qcfg()
        with tempfile.TemporaryDirectory() as workdir:
            # 1. Full pass
            with mock.patch.object(
                tester,
                "curl_run",
                side_effect=[
                    (0, "0.10\n0.12\n0.11\n0.13\n"),
                    (0, "1000"),
                    (0, "200"),
                ],
            ):
                ok, reason = tester.quality_battery(28100, q, workdir)
            self.assertTrue(ok)
            self.assertEqual(reason, "")

            # 2. KA failure
            with mock.patch.object(tester, "curl_run", return_value=(28, "")):
                ok, reason = tester.quality_battery(28100, q, workdir)
            self.assertFalse(ok)
            self.assertEqual(reason, "ka")

            # 3. Jitter spread failure
            with mock.patch.object(
                tester, "curl_run", return_value=(0, "0.05\n0.05\n0.05\n0.90\n")
            ):
                ok, reason = tester.quality_battery(28100, q, workdir)
            self.assertFalse(ok)
            self.assertEqual(reason, "jitter")

            # 4. Download failure (incomplete bytes)
            with mock.patch.object(
                tester,
                "curl_run",
                side_effect=[(0, "0.10\n0.10\n0.10\n0.10\n"), (0, "500")],
            ):
                ok, reason = tester.quality_battery(28100, q, workdir)
            self.assertFalse(ok)
            self.assertEqual(reason, "dl")

            # 5. Upload failure (non-200)
            with mock.patch.object(
                tester,
                "curl_run",
                side_effect=[
                    (0, "0.10\n0.10\n0.10\n0.10\n"),
                    (0, "1000"),
                    (0, "502"),
                ],
            ):
                ok, reason = tester.quality_battery(28100, q, workdir)
            self.assertFalse(ok)
            self.assertEqual(reason, "up")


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

    def test_strict_redirect_validation_rejects_sorry_and_spoofed_hosts(self):
        for bad_c in ("RU", "IR", "CN", "KP", "CU", "SY", "BY"):
            self.assertIn(bad_c, tester.UNSUPPORTED_GEMINI_COUNTRIES)

        self.assertEqual(
            tester.extract_google_loc('{"vXmutd":"%.@.\\"US\\",\\"ZZ\\""}'),
            "US",
        )
        self.assertEqual(
            tester.extract_google_loc('{"vXmutd":"%.@.\\"RU\\",\\"ZZ\\""}'),
            "RU",
        )

        # Valid redirects
        self.assertTrue(
            tester.is_valid_gemini_redirect("https://accounts.google.com/InteractiveLogin")
        )
        self.assertTrue(
            tester.is_valid_gemini_redirect("https://consent.google.com/?continue=https://gemini.google.com")
        )
        self.assertTrue(
            tester.is_valid_gemini_redirect("https://gemini.google.com/app")
        )

        # Invalid / blocked redirects
        self.assertFalse(
            tester.is_valid_gemini_redirect("https://www.google.com/sorry/index?continue=https://gemini.google.com/app")
        )
        self.assertFalse(
            tester.is_valid_gemini_redirect("https://support.google.com/gemini/answer/13594961")
        )
        self.assertFalse(
            tester.is_valid_gemini_redirect("https://unrelated-domain.com/path")
        )
        self.assertFalse(
            tester.is_valid_gemini_redirect("https://evil.com/?redirect=https://gemini.google.com")
        )
        self.assertFalse(
            tester.is_valid_gemini_redirect("https://accounts.google.com.evil.com/login")
        )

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
            self.assertTrue(ok)
            self.assertEqual(status, "PASS_GEMINI")
            self.assertEqual(gloc, "US")
            self.assertEqual(m_curl.call_count, 2)
            m_sleep.assert_called_once_with(0.5)

        # Transient transport error -> retried
        with mock.patch.object(
            tester, "curl_run", side_effect=[(28, ""), (0, good_html)]
        ) as m_curl, mock.patch.object(tester.time, "sleep") as m_sleep:
            ok, status, _ = tester.gemini_check(28100, cfg)
        self.assertTrue(ok)
        self.assertEqual(status, "PASS_GEMINI")
        self.assertEqual(m_curl.call_count, 2)
        m_sleep.assert_called_once_with(0.5)

    def test_no_retry_on_geoblock_or_definitive_redirect(self):
        cfg = {
            "gemini_retries": 3,
            "gemini_retry_delay_s": 1.0,
            "gemini_timeout_s": 6,
            "allowed_countries": {"US", "DE"},
        }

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

        # CAPTCHA /sorry redirect -> immediate GEMINI_BLOCKED, no retry
        sorry_redir = (
            "HTTP/2 302\r\nLocation: https://www.google.com/sorry/index?continue=https://gemini.google.com/app\r\n\r\n"
        )
        with mock.patch.object(
            tester, "curl_run", return_value=(0, sorry_redir)
        ) as m_curl, mock.patch.object(tester.time, "sleep") as m_sleep:
            ok, status, _ = tester.gemini_check(28100, cfg)
        self.assertFalse(ok)
        self.assertEqual(status, "GEMINI_BLOCKED")
        self.assertEqual(m_curl.call_count, 1)
        m_sleep.assert_not_called()


class TestSettingsAliasesAndSourceCollection(unittest.TestCase):
    def test_canonical_and_legacy_aliases_and_defaults(self):
        default_cfg = tester.get_settings({})
        self.assertEqual(default_cfg["latency_max_p95_ms"], 8000.0)
        self.assertEqual(default_cfg["max_jitter_ms"], 1000.0)
        self.assertEqual(default_cfg["min_quality_score"], 40.0)
        self.assertTrue(default_cfg["dedup_egress_ip"])
        self.assertFalse(default_cfg["allow_insecure_tls"])
        self.assertTrue(default_cfg["require_fingerprint"])
        self.assertFalse(default_cfg["include_alive_no_gemini"])
        self.assertEqual(default_cfg["runtime_budget_min"], 90.0)

        legacy_cfg = tester.get_settings({
            "ping_samples": 7,
            "ping_min_success": 4,
            "ping_sample_timeout_s": 6.5,
            "ping_interval_s": 0.4,
            "ping_p95_max_ms": 6500,
            "gemini_retry": 3,
        })
        self.assertEqual(legacy_cfg["latency_samples"], 7)
        self.assertEqual(legacy_cfg["latency_min_success"], 4)
        self.assertEqual(legacy_cfg["latency_timeout_s"], 6.5)
        self.assertEqual(legacy_cfg["latency_interval_s"], 0.4)
        self.assertEqual(legacy_cfg["latency_max_p95_ms"], 6500.0)
        self.assertEqual(legacy_cfg["gemini_retries"], 3)

        args = argparse.Namespace(workers=8, max_configs=150)
        cli_cfg = tester.get_settings({"workers": 16, "max_configs": 20000}, args)
        self.assertEqual(cli_cfg["workers"], 8)
        self.assertEqual(cli_cfg["max_configs"], 150)

    def test_collect_items_records_404_and_reconciles_unique_counts(self):
        url_ok = "https://example.com/sub1.txt"
        url_404 = "https://example.com/missing.txt"
        l_ff = "vless://uuid@srv.com:443?security=tls&fp=firefox&sni=srv.com#f"
        l_cr = "vless://uuid@srv.com:443?security=tls&fp=chrome&sni=srv.com#c"

        def fake_fetch(url, timeout=25):
            if url == url_ok:
                return f"{l_ff}\n{l_cr}\n"
            raise urllib.error.HTTPError(url, 404, "Not Found", {}, None)

        with mock.patch.object(tester, "fetch_url", side_effect=fake_fetch), \
             mock.patch.object(tester.time, "sleep"):
            items, stats = tester.collect_items([url_ok, url_404], require_fp=True)

        self.assertEqual(len(items), 1)
        self.assertEqual(len(stats), 2)
        self.assertEqual(stats[0]["status"], "OK")
        # Unique reconciled AFTER pass-2 fp dedup -> matches len(items)
        self.assertEqual(stats[0]["unique"], 1)
        self.assertEqual(stats[1]["status"], "HTTP 404")
        self.assertEqual(stats[1]["fetched"], 0)


class TestIranEligibilityAndGreyNoise(unittest.TestCase):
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

        self.assertEqual([n["name"] for n in iran_ok], ["ir_clean"])
        self.assertEqual([n["name"] for n in gn_excl], ["ir_bad_gn"])

        links = tester.build_final_subscription(gemini_ok, iran_ok, alive_only, cfg)
        self.assertEqual(len(links), 2)
        self.assertTrue(any("1.1.1.1" in link for link in links))
        self.assertTrue(any("5.5.5.5" in link for link in links))
        self.assertFalse(any("8.8.8.8" in link for link in links))


class TestReadinessXrayErrorsAndScheduling(unittest.TestCase):
    def test_wait_for_port_retries_and_early_exit(self):
        fake_sock = mock.MagicMock()
        fake_sock.__enter__.return_value = fake_sock
        side_effects = [OSError("refused"), OSError("refused"), fake_sock]

        with mock.patch.object(
            tester.socket, "create_connection", side_effect=side_effects
        ) as m_conn, mock.patch.object(tester.time, "sleep") as m_sleep:
            self.assertTrue(tester.wait_for_port(28100, timeout=2.0, poll_interval=0.05))
        self.assertEqual(m_conn.call_count, 3)
        self.assertEqual(m_sleep.call_count, 2)

        dead_proc = mock.MagicMock()
        dead_proc.poll.return_value = 23
        with mock.patch.object(tester.socket, "create_connection") as m_conn2:
            self.assertFalse(tester.wait_for_port(28100, timeout=2.0, proc=dead_proc))
        m_conn2.assert_not_called()

    def test_start_xray_distinguishes_config_error_and_port_timeout(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            err_path = os.path.join(tmpdir, "xray.err")

            # Case 1: Process exited early -> XRAY_CONFIG_ERROR with stderr snippet
            exited_proc = mock.MagicMock()
            exited_proc.poll.return_value = 23

            def fake_popen_exit(*args, **kwargs):
                kwargs["stderr"].write(b"2026/12/02 10:00:00 [Error] failed to load config: invalid reality publicKey\n")
                kwargs["stderr"].flush()
                return exited_proc

            with mock.patch.object(tester.subprocess, "Popen", side_effect=fake_popen_exit), \
                 mock.patch.object(tester, "wait_for_port", return_value=False):
                with self.assertRaises(tester.XrayStartError) as ctx:
                    tester.start_xray("xray", "cfg.json", 28100, timeout=1.0, err_path=err_path)

            self.assertEqual(ctx.exception.status, "XRAY_CONFIG_ERROR")
            self.assertIn("invalid reality publicKey", ctx.exception.detail)
            exited_proc.kill.assert_not_called()

            # Case 2: Process still running past timeout -> XRAY_PORT_TIMEOUT & kill
            hung_proc = mock.MagicMock()
            hung_proc.poll.return_value = None
            with mock.patch.object(tester.subprocess, "Popen", return_value=hung_proc), \
                 mock.patch.object(tester, "wait_for_port", return_value=False):
                with self.assertRaises(tester.XrayStartError) as ctx2:
                    tester.start_xray("xray", "cfg.json", 28100, timeout=1.0, err_path=err_path)

            self.assertEqual(ctx2.exception.status, "XRAY_PORT_TIMEOUT")
            hung_proc.kill.assert_called_once()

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
    def test_summary_separates_timeouts_from_xray_config_errors_and_writes_report(self):
        cfg = tester.get_settings({"runtime_budget_min": 90, "allowed_countries": ["US", "DE"]})
        gem_node = {
            "raw": f"vless://u@1.1.1.1:443?security=reality&pbk={VALID_PBK}&fp=chrome#us1",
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
        }
        results = [
            gem_node,
            {"status": "XRAY_CONFIG_ERROR", "alive": False, "xray_error": "invalid publicKey"},
            {"status": "PING_TIMEOUT", "alive": False},
            {"status": "PING_CONN_ERROR", "alive": False},
            {"status": "GEMINI_QFAIL", "alive": True, "gemini": True, "quality_ok": False, "q_fail": "dl"},
        ]
        sub_stats = [
            {
                "url": "https://raw.githubusercontent.com/user/repo/main/sub.txt",
                "status": "OK",
                "fetched": 100,
                "unique": 5,
                "alive": 2,
                "gemini": 2,
                "final": 1,
            },
            {
                "url": "https://radarhub.top/by-protocol/vless.txt",
                "status": "HTTP 404",
                "fetched": 0,
                "unique": 0,
                "alive": 0,
                "gemini": 0,
                "final": 0,
            },
        ]

        summary = tester.build_summary(
            results=results,
            gn_excluded=[],
            final_links=[gem_node["raw"]],
            gemini_ok=[gem_node],
            iran_ok=[],
            alive_only=[],
            cfg=cfg,
            sched_stats={"cancelled": 0, "unsubmitted": 0, "in_flight_timeout": 0, "budget_exhausted": False},
            started_mono=time.monotonic() - 60.0,
            refine_stats={"low_score_rejects": 2, "egress_ip_dedup": 1},
        )

        # Only PING_TIMEOUT counts as timeout (NOT XRAY_CONFIG_ERROR or PING_CONN_ERROR)
        self.assertEqual(summary["timeouts"], 1)
        self.assertEqual(summary["xray_config_errors"], 1)
        self.assertEqual(summary["ping_conn_errors"], 1)

        with tempfile.TemporaryDirectory() as tmpdir:
            report_path = os.path.join(tmpdir, "REPORT.md")
            tester.write_report(
                report_path,
                sub_stats,
                summary,
                [gem_node],
                time.time() - 60.0,
                "Github-Gemini",
            )
            with open(report_path, "r", encoding="utf-8") as f:
                md = f.read()

        for expected_fragment in (
            "Runtime Budget:",
            "Tested: 5",
            "Quality fail: 1 (dl=1)",
            "Low score reject: 2",
            "Egress IP dedup: 1",
            "Timeouts: 1 (ping=1, xray_port=0, gemini=0, in-flight=0)",
            "Xray config errors: 1 | Ping conn errors: 1",
            "## Failure and status breakdown",
            "## Top Xray startup errors",
            "invalid publicKey",
            "## Final subscription profile breakdown",
            "| vless | reality | tcp | 443 | 1 |",
            "| Rank | Country | Score | Ping | Median | P95 | Jitter | Success |",
            "| Subscription | Fetched | Unique | Alive | Gemini | Final | Rate | Status |",
            "radarhub.top/vless.txt",
            "HTTP 404",
        ):
            self.assertIn(expected_fragment, md)


if __name__ == "__main__":
    unittest.main(verbosity=2)
