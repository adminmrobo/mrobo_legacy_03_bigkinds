import json
import os
import sys
import threading
import unittest
import urllib.error
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from newsbot import data, eventstudy, learner, service, writer  # noqa: E402
from newsbot.server import make_server  # noqa: E402


class LearnTest(unittest.TestCase):
    def setUp(self):
        self.m = learner.learn()

    def test_rank_and_unit(self):
        self.assertEqual(self.m["field_rank"][0]["name"], "영업이익")
        self.assertEqual(self.m["unit"], "억원")

    def test_cuts_from_examples(self):
        cuts = {(c["below"], c["above"]): c["at"] for c in self.m["cuts"]}
        self.assertAlmostEqual(cuts[("증가", "급증")], (34.5 + 61.0) / 2)
        self.assertAlmostEqual(cuts[("소폭 증가", "증가")], (8.1 + 23.1) / 2)
        self.assertEqual(learner.word_for(108.1, self.m), "급증")
        self.assertEqual(learner.word_for(-58.2, self.m), "급감")
        self.assertEqual(learner.word_for(6.0, self.m), "소폭 증가")

    def test_partial_learning_has_fewer_words(self):
        self.assertLess(len(learner.learn_partial(3)["words"]), len(self.m["words"]))


class WriterTest(unittest.TestCase):
    def test_josa(self):
        self.assertEqual(writer.josa("한결전자(가상)", "은는"), "한결전자(가상)는")
        self.assertEqual(writer.josa("다온식품(가상)", "은는"), "다온식품(가상)은")
        self.assertEqual(writer.josa("영업이익", "이가"), "영업이익이")

    def test_eok(self):
        self.assertEqual(writer.eok(412000), "4,120억원")
        self.assertEqual(writer.eok(2310), "23.1억원")
        self.assertEqual(writer.eok(2100), "21억원")

    def test_v1_has_errors_v3_has_none(self):
        d = data.DISC_BY_ID["D20171102001"]
        a1, a3 = writer.v1(d), writer.v3(d)
        self.assertIn("은(는)", a1["text"])
        self.assertTrue(any(i["kind"] == "부호" for i in a1["issues"]))
        self.assertNotIn("(는)", " ".join(a3["paragraphs"]))
        self.assertIn("58.2% 급감", a3["headline"])

    def test_sign_change_headlines(self):
        self.assertIn("흑자전환", writer.v3(data.DISC_BY_ID["D20171101001"])["headline"])
        self.assertIn("적자전환", writer.v3(data.DISC_BY_ID["D20171106001"])["headline"])
        self.assertIn("적자 폭은 줄어", writer.v3(data.DISC_BY_ID["D20171110001"])["headline"])

    def test_stake_only_in_v3(self):
        d = data.DISC_BY_ID["D20171115001"]
        self.assertFalse(writer.v2(d)["supported"])
        a = writer.v3(d)
        self.assertIn("3.65%p 늘려", a["headline"])
        pie = a["charts"][1]
        self.assertAlmostEqual(sum(pie["values"]), 100, places=6)


class GoodBadTest(unittest.TestCase):
    def test_labels(self):
        got = {j["id"]: j["label"] for j in eventstudy.all_judgements()}
        self.assertEqual(got["D20171108001"], "GOOD")
        self.assertEqual(got["D20171102001"], "BAD")
        self.assertEqual(got["D20171030001"], "NEUTRAL")

    def test_car_is_sum_of_window(self):
        j = eventstudy.judge(data.DISC_BY_ID["D20171101001"])
        s = sum(p["ar"] for p in j["path"] if 0 <= p["k"] <= 2)
        self.assertAlmostEqual(s, j["car"], places=2)

    def test_ols(self):
        a, b = eventstudy.ols([0, 1, 2, 3], [1, 3, 5, 7])
        self.assertAlmostEqual(a, 1)
        self.assertAlmostEqual(b, 2)


class ApiTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv = make_server(0)
        cls.port = cls.srv.server_address[1]
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()

    def get(self, path, key=service.API_KEY):
        req = urllib.request.Request("http://127.0.0.1:%d%s" % (self.port, path))
        if key:
            req.add_header("X-API-Key", key)
        try:
            with urllib.request.urlopen(req) as r:
                return r.status, json.loads(r.read())
        except urllib.error.HTTPError as e:
            return e.code, json.loads(e.read())

    def test_key_required(self):
        self.assertEqual(self.get("/api/v1/companies", key=None)[0], 401)

    def test_endpoints(self):
        self.assertEqual(len(self.get("/api/v1/companies")[1]["items"]), 6)
        s, b = self.get("/api/v1/articles/D20171108001?version=3")
        self.assertEqual(s, 200)
        self.assertIn("급증", b["headline"])
        s, b = self.get("/api/v1/curation/D20171101001")
        self.assertEqual(b["group"], "실적발표")
        self.assertEqual(b["goodbad"]["label"], "GOOD")
        self.assertEqual(self.get("/api/v1/goodbad/D99999999999")[0], 404)
        self.assertEqual(len(self.get("/api/v1/learn?n=6")[1]["corpus"]), 6)


if __name__ == "__main__":
    unittest.main()
