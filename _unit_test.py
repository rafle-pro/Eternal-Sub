#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Unit tests for Github-Gemini Subscription Builder (tester.py v2.3).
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

        # ws / grpc with valid reality pbk and even hex sid
        o4 = tester.link_outbound(
            "vless://u@w.com:443?security=tls&type=ws&host=w.com&path=%2Fws#z"
        )
        self.assertEqual(o4["streamSettings"]["wsSettings"]["path"], "/ws")
        o5 = tester.link_outbound(
            f"vless://u@g.com:443?security=reality&type=grpc&serviceName=svc&pbk={VALID_PBK}&sid=12ab&fp=chrome&sni=g.com#z"
        )
        self.assertEqual(
            o5["streamSettings"]["grpcSettings"]["serviceName"], "svc"
        )

    def test_allow_insecure_fidelity_and_prevalidation(self):
        o_strict = tester.link_outbound(
            "vless://u@t.com:443?security=tls&sni=t.com&fp=chrome#strict"
        )
        self.assertFalse(o_strict["streamSettings"]["tlsSettings"]["allowInsecure"])

        o_link_ins = tester.link_outbound(
            "vless://u@t.com:443?security=tls&sni=t.com&fp=chrome&allowInsecure=1#ins"
        )
        self.assertTrue(o_link_ins["streamSettings"]["tlsSettings"]["allowInsecure"])

        o_override = tester.link_outbound(
            "vless://u@t.com:443?security=tls&sni=t.com&fp=chrome#strict",
            allow_insecure_override=True,
        )
        self.assertTrue(o_override["streamSettings"]["tlsSettings"]["allowInsecure"])

        # flow=none normalized to empty (rescued valid link)
        o_flow_none = tester.link_outbound(
            "vless://u@t.com:443?security=tls&type=ws&flow=none&fp=chrome#ok"
        )
        self.assertIsNotNone(o_flow_none)
        self.assertNotIn("flow", o_flow_none["settings"]["vnext"][0]["users"][0])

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
            tester.link_outbound(
                f"vless://u@t.com:443?security=reality&pbk={VALID_PBK}&sid=zz&sni=t.com#badsid"
            )
        )
        self.assertIsNone(
            tester.link_outbound(
                f"vless://u@t.com:443?security=reality&pbk={VALID_PBK}&sid=123&sni=t.com#oddsid"
            )
        )
        self.assertIsNone(
            tester.link_outbound("vless://u@t.com:443?security=tls&type=ws&flow=xtls-rprx-vision#badflow")
        )
        self.assertIsNone(
            tester.link_outbound("vless://u@t.com:443?security=tls&type=tcp&flow=xtls-rprx-direct#oldflow")
        )
        self.assertIsNone(
            tester.link_outbound("vless://u@t.com:443?security=tls&type=quic#quic")
        )

    def test_ws_non_443_detection(self):
        ws_8443 = tester.link_outbound(
            "vless://u@141.193.213.21:8443?security=tls&type=ws&fp=chrome#ws8443"
        )
        ws_443 = tester.link_outbound(
            "vless://u@141.193.213.21:443?security=tls&type=ws&fp=chrome#ws443"
        )
        reality_8443 = tester.link_outbound(
            f"vless://u@1.2.3.4:8443?security=reality&type=tcp&pbk={VALID_PBK}&fp=chrome#r8443"
        )
        self.assertTrue(tester.is_blocked_ws_non_443(ws_8443))
        self.assertFalse(tester.is_blocked_ws_non_443(ws_443))
        self.assertFalse(tester.is_blocked_ws_non_443(reality_8443))

    def test_fingerprint_gate_and_dedup(self):
        chrome_link = "vless://uuid@srv.com:443?security=tls&fp=chrome&sni=srv.com#c"
        firefox_link = "vless://uuid@srv.com:443?security=tls&fp=firefox&sni=srv.com#f"
        nofp_link = "vless://uuid@srv.com:443?security=tls&sni=srv.com#n"

        self.assertTrue(tester.link_has_fp(chrome_link))
        self.assertFalse(tester.link_has_fp(nofp_link))
        self.assertEqual(tester.fp_priority(chrome_link), (0, 1))
        self.assertEqual(tester.fp_priority(firefox_link), (1, 1))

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
        res = tester.deduplicate_by_fp_priority([
            {"raw": r_ip, "name": "ip"},
            {"raw": r_dom, "name": "dom"},
        ])
        self.assertEqual(len(res), 1)
        self.assertEqual(res[0]["raw"], r_dom)

        # VMess CDN host/path preserved
        vm1 = _vmess_link("chrome", net="ws", host="cdn1.com", path="/a")
        vm2 = _vmess_link("chrome", net="ws", host="cdn2.com", path="/b")
        self.assertNotEqual(tester.base_signature(vm1), tester.base_signature(vm2))


class TestTcpPrecheckAndPrefilter(unittest.TestCase):
    def test_prefilter_dedup_endpoints_ws8443_and_udp_bypass(self):
        cfg = tester.get_settings({
            "tcp_precheck": True,
            "tcp_precheck_timeout_s": 1.0,
            "tcp_precheck_workers": 8,
            "block_ws_non_443": True,
        })

        items = [
            # Two configs sharing same reachable TCP endpoint -> probed ONCE
            {"raw": f"vless://u1@1.1.1.1:443?security=reality&pbk={VALID_PBK}&fp=chrome#a", "name": "a"},
            {"raw": f"vless://u2@1.1.1.1:443?security=reality&pbk={VALID_PBK}&fp=chrome#b", "name": "b"},
            # Dead TCP endpoint -> dropped
            {"raw": f"vless://u3@2.2.2.2:443?security=reality&pbk={VALID_PBK}&fp=chrome#dead", "name": "dead"},
            # WS on 8443 -> blocked before TCP probe
            {"raw": "vless://u4@3.3.3.3:8443?security=tls&type=ws&fp=chrome#ws8443", "name": "ws8443"},
            # Invalid link -> counted as pre_unsupported
            {"raw": "vless://u5@4.4.4.4:0?security=tls&fp=chrome#bad", "name": "bad"},
            # UDP (kcp) -> bypasses TCP precheck
            {"raw": "vless://u6@5.5.5.5:9000?security=tls&type=kcp&fp=chrome#kcp", "name": "kcp"},
        ]

        probed = []

        def fake_tcp(host, port, timeout=2.0):
            probed.append((host, port))
            return host == "1.1.1.1"

        with mock.patch.object(tester, "tcp_probe_endpoint", side_effect=fake_tcp):
            kept, pstats = tester.prefilter_and_tcp_precheck(
                items, cfg, deadline=time.monotonic() + 10.0
            )

        self.assertEqual([it["name"] for it in kept], ["a", "b", "kcp"])
        self.assertEqual(sorted(probed), [("1.1.1.1", 443), ("2.2.2.2", 443)])
        self.assertEqual(pstats["pre_unsupported"], 1)
        self.assertEqual(pstats["ws_non_443_filtered"], 1)
        self.assertEqual(pstats["tcp_dropped"], 1)
        self.assertEqual(pstats["unique_endpoints"], 2)
        self.assertEqual(pstats["reachable_endpoints"], 1)
        self.assertEqual(pstats["skipped_udp"], 1)


class TestLatencyStatisticsSustainedAndTrace(unittest.TestCase):
    def test_rank_index_p95(self):
        self.assertEqual(tester.compute_p95([250.0]), 250.0)
        self.assertEqual(tester.compute_p95([500, 100, 300, 200, 400]), 500.0)
        vals20 = [float(i * 50) for i in range(1, 21)]
        self.assertEqual(tester.compute_p95(vals20), 1000.0)
        vals21 = [float(i * 10) for i in range(1, 22)]
        self.assertEqual(tester.compute_p95(vals21), 200.0)

    def test_measure_latency_fail_fast_with_min_4_of_5(self):
        cfg = {
            "latency_samples": 5,
            "latency_min_success": 4,
            "latency_timeout_s": 4,
            "latency_connect_timeout_s": 2.5,
            "latency_interval_s": 0.1,
            "max_latency_ms": 5000,
            "latency_max_p95_ms": 8000,
            "max_jitter_ms": 800,
            "fail_fast_latency": True,
        }

        # 4 of 5 succeed -> passes; dominant loc=DE
        responses = [
            (0, _trace_payload("DE", "1.1.1.1", 0.200)),
            (28, ""),
            (0, _trace_payload("DE", "1.1.1.1", 0.300)),
            (0, _trace_payload("US", "2.2.2.2", 0.350)),
            (0, _trace_payload("DE", "1.1.1.1", 0.450)),
        ]
        with mock.patch.object(tester, "curl_run", side_effect=responses) as m_curl, \
             mock.patch.object(tester.time, "sleep"):
            res = tester.measure_latency(28100, cfg)

        self.assertEqual(m_curl.call_count, 5)
        self.assertTrue(res["passed"])
        self.assertEqual(res["latency_samples_ok"], 4)
        self.assertAlmostEqual(res["success_rate"], 0.8, places=4)
        self.assertEqual(res["dominant_loc"], "DE")
        self.assertEqual(res["dominant_ip"], "1.1.1.1")
        # Confirm --connect-timeout is passed
        first_args = m_curl.call_args_list[0][0][0]
        self.assertIn("--connect-timeout", first_args)

        # With min_success=4 of 5, just 2 failures trigger immediate fail-fast!
        with mock.patch.object(
            tester, "curl_run", side_effect=[(28, ""), (28, ""), (0, "")]
        ) as m_ff, mock.patch.object(tester.time, "sleep"):
            res_ff = tester.measure_latency(28100, cfg)

        self.assertFalse(res_ff["passed"])
        self.assertEqual(res_ff["reject_reason"], "PING_TIMEOUT")
        self.assertEqual(m_ff.call_count, 2)

    def test_sustained_stability_check(self):
        cfg = tester.get_settings({
            "sustained_check": True,
            "sustained_delay_s": 0.0,
            "sustained_probes": 3,
            "sustained_min_success": 3,
            "sustained_timeout_s": 4.0,
            "latency_max_p95_ms": 8000,
        })

        # Pass all 3
        ok_resps = [
            (0, _trace_payload("NL", "9.9.9.9", 0.300)),
            (0, _trace_payload("NL", "9.9.9.9", 0.320)),
            (0, _trace_payload("NL", "9.9.9.9", 0.310)),
        ]
        with mock.patch.object(tester, "curl_run", side_effect=ok_resps), \
             mock.patch.object(tester.time, "sleep"):
            ok, reason = tester.sustained_stability_check(28100, cfg)
        self.assertTrue(ok)
        self.assertEqual(reason, "")

        # Drop on first probe -> immediate fail-fast
        with mock.patch.object(
            tester, "curl_run", side_effect=[(28, ""), (0, "")]
        ) as m_drop, mock.patch.object(tester.time, "sleep"):
            ok2, reason2 = tester.sustained_stability_check(28100, cfg)
        self.assertFalse(ok2)
        self.assertEqual(reason2, "drop")
        self.assertEqual(m_drop.call_count, 1)

        # Latency spike above max_p95_ms -> spike fail
        spike_resps = [
            (0, _trace_payload("NL", "9.9.9.9", 0.300)),
            (0, _trace_payload("NL", "9.9.9.9", 9.500)),
            (0, _trace_payload("NL", "9.9.9.9", 0.310)),
        ]
        with mock.patch.object(tester, "curl_run", side_effect=spike_resps), \
             mock.patch.object(tester.time, "sleep"):
            ok3, reason3 = tester.sustained_stability_check(28100, cfg)
        self.assertFalse(ok3)
        self.assertEqual(reason3, "spike")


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
        self.assertEqual(
            tester.calculate_quality_score(dict(node, quality_ok=False)), 57.5
        )

    def test_refine_counts_only_eligible_groups_when_include_alive_false(self):
        cfg = tester.get_settings({
            "include_alive_no_gemini": False,
            "min_quality_score": 45.0,
            "dedup_egress_ip": True,
        })
        gem = [
            {"name": "g1", "ip": "1.1.1.1", "quality_score": 80.0},
            {"name": "g2_dup", "ip": "1.1.1.1", "quality_score": 70.0},
            {"name": "g3_low", "ip": "2.2.2.2", "quality_score": 30.0},
        ]
        # alive_only has 5 low-score/dup nodes that MUST NOT inflate funnel stats
        alive_only = [
            {"name": f"a{i}", "ip": "9.9.9.9", "quality_score": 20.0}
            for i in range(5)
        ]

        gem2, _, _, rstats = tester.refine_ranked_groups(gem, [], alive_only, cfg)
        self.assertEqual([x["name"] for x in gem2], ["g1"])
        self.assertEqual(rstats["low_score_rejects"], 1)
        self.assertEqual(rstats["egress_ip_dedup"], 1)


class TestGeminiParserAndRetry(unittest.TestCase):
    def test_multi_header_parser_and_strict_redirects(self):
        raw = (
            "HTTP/1.1 200 Connection established\r\n\r\n"
            "HTTP/2 302 \r\n"
            "Location: https://accounts.google.com/InteractiveLogin\r\n\r\n"
            "<html>HTTP/1.1 500 Fake body</html>"
        )
        code, headers, body = tester.parse_curl_http_response(raw)
        self.assertEqual(code, "302")
        self.assertEqual(headers["location"], "https://accounts.google.com/InteractiveLogin")
        self.assertIn("Fake body", body)

        self.assertTrue(
            tester.is_valid_gemini_redirect("https://accounts.google.com/InteractiveLogin")
        )
        self.assertFalse(
            tester.is_valid_gemini_redirect("https://www.google.com/sorry/index?continue=https://gemini.google.com/app")
        )
        self.assertFalse(
            tester.is_valid_gemini_redirect("https://support.google.com/gemini/answer/13594961")
        )
        self.assertFalse(
            tester.is_valid_gemini_redirect("https://accounts.google.com.evil.com/login")
        )

    def test_retry_transient_and_no_retry_geoblock(self):
        cfg = {
            "gemini_retries": 2,
            "gemini_retry_delay_s": 0.5,
            "gemini_timeout_s": 6,
            "allowed_countries": {"US", "DE"},
        }
        good_html = (
            "HTTP/2 200\r\n\r\n"
            + '{"vXmutd":"%.@.\\"US\\",\\"ZZ\\""}'
            + ("A" * 3000)
        )

        with mock.patch.object(
            tester,
            "curl_run",
            side_effect=[(0, "HTTP/2 503\r\n\r\nBusy"), (0, good_html)],
        ) as m_curl, mock.patch.object(tester.time, "sleep") as m_sleep:
            ok, status, gloc = tester.gemini_check(28100, cfg)
        self.assertTrue(ok)
        self.assertEqual(status, "PASS_GEMINI")
        self.assertEqual(gloc, "US")
        self.assertEqual(m_curl.call_count, 2)
        m_sleep.assert_called_once_with(0.5)

        geoblock = "HTTP/2 200\r\n\r\nNot available in your country" + ("x" * 3000)
        with mock.patch.object(
            tester, "curl_run", return_value=(0, geoblock)
        ) as m_geo, mock.patch.object(tester.time, "sleep") as m_sleep2:
            ok2, status2, _ = tester.gemini_check(28100, cfg)
        self.assertFalse(ok2)
        self.assertEqual(status2, "GEMINI_BLOCKED")
        self.assertEqual(m_geo.call_count, 1)
        m_sleep2.assert_not_called()


class TestReadinessXrayStdoutCaptureAndIran(unittest.TestCase):
    def test_start_xray_captures_stdout_error_skipping_banner(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            err_path = os.path.join(tmpdir, "xray.err")
            exited_proc = mock.MagicMock()
            exited_proc.poll.return_value = 23

            def fake_popen(*args, **kwargs):
                # Xray writes banner + startup errors to stdout (redirected to err_file)
                kwargs["stdout"].write(
                    b"Xray 25.1.1 (Xray, Penetrates Everything) Custom\n"
                    b"A unified platform for anti-censorship.\n"
                    b"Failed to start: main: failed to load config files: invalid flow\n"
                )
                kwargs["stdout"].flush()
                return exited_proc

            with mock.patch.object(tester.subprocess, "Popen", side_effect=fake_popen), \
                 mock.patch.object(tester, "wait_for_port", return_value=False):
                with self.assertRaises(tester.XrayStartError) as ctx:
                    tester.start_xray("xray", "cfg.json", 28100, timeout=1.0, err_path=err_path)

            self.assertEqual(ctx.exception.status, "XRAY_CONFIG_ERROR")
            self.assertIn("failed to load config files: invalid flow", ctx.exception.detail)

    def test_iran_eligibility_sustained_and_greynoise(self):
        cfg = tester.get_settings({
            "include_alive_no_gemini": False,
            "require_fingerprint": True,
            "greynoise_filter": True,
            "greynoise_block_classifications": ["suspicious", "malicious"],
            "allowed_countries": ["US", "DE"],
            "sustained_check": True,
            "sustained_delay_s": 0.0,
        })
        item = {
            "raw": "vless://uuid@5.5.5.5:443?security=tls&fp=chrome&sni=example.com#ir1",
            "sub": "local:test",
            "name": "ir1",
        }
        fake_proc = mock.MagicMock()

        with tempfile.TemporaryDirectory() as workdir:
            # Passes quality, fails sustained -> IRAN_SUSTAIN_FAIL
            with mock.patch.object(tester, "start_xray", return_value=fake_proc), \
                 mock.patch.object(
                     tester,
                     "curl_run",
                     return_value=(0, _trace_payload("IR", "5.5.5.5", 0.120)),
                 ), \
                 mock.patch.object(tester, "quality_battery", return_value=(True, "")), \
                 mock.patch.object(
                     tester, "sustained_stability_check", return_value=(False, "drop")
                 ):
                res = tester.test_config("xray", item, cfg, workdir)
            self.assertEqual(res["status"], "IRAN_SUSTAIN_FAIL")
            self.assertFalse(res["sustained_ok"])

        # Categorize excludes IRAN_SUSTAIN_FAIL, keeps clean PASS_IRAN even with include_alive_no_gemini=False
        results = [
            {
                "raw": "vless://u@5.5.5.5:443?security=tls&fp=chrome#ir_ok",
                "name": "ir_ok",
                "loc": "IR",
                "ip": "5.5.5.5",
                "alive": True,
                "gemini": False,
                "quality_ok": True,
                "sustained_ok": True,
                "status": "PASS_IRAN",
                "quality_score": 70.0,
                "median_ping": 150.0,
                "p95_ping": 200.0,
            },
            {
                "raw": "vless://u@6.6.6.6:443?security=tls&fp=chrome#ir_sfail",
                "name": "ir_sfail",
                "loc": "IR",
                "ip": "6.6.6.6",
                "alive": True,
                "gemini": False,
                "quality_ok": True,
                "sustained_ok": False,
                "status": "IRAN_SUSTAIN_FAIL",
                "quality_score": 80.0,
                "median_ping": 120.0,
                "p95_ping": 150.0,
            },
        ]
        gem, ir, alive_only = tester.categorize_and_rank_results(results, cfg)
        self.assertEqual([n["name"] for n in ir], ["ir_ok"])
        links = tester.build_final_subscription(gem, ir, alive_only, cfg)
        self.assertEqual(len(links), 1)
        self.assertIn("5.5.5.5", links[0])


class TestSettingsAndReporting(unittest.TestCase):
    def test_settings_json_compatibility_and_aliases(self):
        legacy = tester.get_settings({
            "ping_samples": 6,
            "ping_min_success": 4,
            "ping_p95_max_ms": 7500,
            "gemini_retry": 2,
        })
        self.assertEqual(legacy["latency_samples"], 6)
        self.assertEqual(legacy["latency_min_success"], 4)
        self.assertEqual(legacy["latency_max_p95_ms"], 7500.0)
        self.assertEqual(legacy["gemini_retries"], 2)

        settings_path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "settings.json"
        )
        if os.path.isfile(settings_path):
            raw = tester.load_settings(settings_path)
            cfg = tester.get_settings(raw)
            self.assertEqual(cfg["workers"], raw["workers"])
            self.assertEqual(cfg["latency_min_success"], raw["latency_min_success"])
            self.assertTrue(cfg["tcp_precheck"])
            self.assertTrue(cfg["block_ws_non_443"])
            self.assertTrue(cfg["sustained"]["enabled"])

    def test_write_report_includes_v23_diagnostics(self):
        cfg = tester.get_settings({"runtime_budget_min": 90, "allowed_countries": ["US"]})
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
            "sustained_ok": True,
            "status": "PASS_GEMINI",
        }
        results = [
            gem_node,
            {
                "alive": True,
                "gemini": True,
                "quality_ok": True,
                "sustained_ok": False,
                "s_fail": "drop",
                "status": "GEMINI_SUSTAIN_FAIL",
            },
        ]
        sub_stats = [{
            "url": "https://raw.githubusercontent.com/user/repo/main/sub.txt",
            "status": "OK",
            "fetched": 50,
            "unique": 10,
            "alive": 2,
            "gemini": 2,
            "final": 1,
        }]
        summary = tester.build_summary(
            results=results,
            gn_excluded=[],
            final_links=[gem_node["raw"]],
            gemini_ok=[gem_node],
            iran_ok=[],
            alive_only=[],
            cfg=cfg,
            sched_stats={"cancelled": 0, "unsubmitted": 0, "in_flight_timeout": 0, "budget_exhausted": False},
            started_mono=time.monotonic() - 30.0,
            refine_stats={"low_score_rejects": 1, "egress_ip_dedup": 2},
            pre_stats={
                "pre_unsupported": 5,
                "ws_non_443_filtered": 3,
                "tcp_dropped": 40,
                "unique_endpoints": 50,
                "reachable_endpoints": 10,
                "duration_s": 4.2,
            },
        )

        with tempfile.TemporaryDirectory() as tmpdir:
            report_path = os.path.join(tmpdir, "REPORT.md")
            tester.write_report(
                report_path,
                sub_stats,
                summary,
                [gem_node],
                time.time() - 30.0,
                "Github-Gemini",
            )
            with open(report_path, "r", encoding="utf-8") as f:
                md = f.read()

        for fragment in (
            "Pre-filtered: unsupported=5, ws_non_443=3",
            "TCP precheck: dropped=40 (reachable endpoints: 10/50 in 4.2s)",
            "Sustained fail: 1 (drop=1)",
            "Low score reject: 1",
            "Egress IP dedup: 2",
        ):
            self.assertIn(fragment, md)


if __name__ == "__main__":
    unittest.main(verbosity=2)
