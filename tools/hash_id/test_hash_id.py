import json
import tempfile
import unittest
from pathlib import Path

import hash_id


def write(path: Path, text: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


AGENT = "# Doc\n\n> 대상: 에이전트용 문서입니다.\n\n"
USER = "# Doc\n\n> 대상: 사용자용 문서입니다.\n\n"


class HashIdTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        base = Path(self.tmp.name)
        self.repo = base / "repo"
        self.root = base / "hash-registry"
        write(self.root / "config.json",
              json.dumps({"repositories": {"repo": str(self.repo)}}))
        write(self.repo / "a.ko.md",
              AGENT + "## 첫 절 [a1b2c3]\n\n본문 [[d4e5f6]]\n\n## 둘째 절 [111aaa]\n\n끝\n")
        write(self.repo / "a.md",
              "# Doc\n\n> Audience: this document is for agents.\n\n"
              "## First [a1b2c3]\n\nBody\n\n## Second [111aaa]\n\nEnd\n")
        write(self.repo / "u.ko.md", USER + "## 사용자 절\n\n해시 없음\n")

    def tearDown(self):
        self.tmp.cleanup()

    def run_cmd(self, *argv):
        return hash_id.main(["--registry-root", str(self.root), *argv])

    def test_new_id_avoids_taken(self):
        seq = iter(["a1b2c3", "ffffff"])
        self.assertEqual(hash_id.new_id({"a1b2c3"}, rand=lambda n: next(seq)),
                         "ffffff")

    def test_update_get_check_roundtrip(self):
        self.assertEqual(self.run_cmd("define", "--repo", "repo",
                                      "--id", "d4e5f6", "정의된 문자열"), 0)
        self.assertEqual(self.run_cmd("update"), 0)
        reg = json.loads((self.root / "repo/agent/registry.json")
                         .read_text(encoding="utf-8"))
        self.assertEqual(set(reg["section"]), {"a1b2c3", "111aaa"})
        sec = reg["section"]["a1b2c3"]
        # repository/document/title are define IDs, not raw strings
        self.assertEqual(reg["define"][sec["repository"]], "repo")
        self.assertIn(reg["define"][sec["document"]], ("a.ko.md", "a.md"))
        self.assertGreater(sec["characters"], 0)
        self.assertEqual(reg["order"], ["a1b2c3", "111aaa"])
        user_reg = json.loads((self.root / "repo/user/registry.json")
                              .read_text(encoding="utf-8"))
        self.assertEqual(user_reg["section"], {})
        self.assertEqual(self.run_cmd("check"), 0)
        self.assertEqual(self.run_cmd("get", "a1b2c3"), 0)
        self.assertEqual(self.run_cmd("get", "d4e5f6"), 0)
        self.assertEqual(self.run_cmd("get", "000000"), 1)

    def test_expand_substitute(self):
        self.assertEqual(self.run_cmd("define", "--repo", "repo",
                                      "--id", "d4e5f6", "정의된 문자열"), 0)
        f = self.repo / "x.md"
        write(f, "값은 정의된 문자열 입니다\n")
        self.assertEqual(self.run_cmd("substitute", str(f), "--write"), 0)
        self.assertIn("[[d4e5f6]]", f.read_text(encoding="utf-8"))
        self.assertEqual(self.run_cmd("expand", str(f), "--write"), 0)
        self.assertIn("정의된 문자열", f.read_text(encoding="utf-8"))
        write(f, "[[000000]]\n")
        self.assertEqual(self.run_cmd("expand", str(f)), 1)

    def test_check_catches_problems(self):
        self.assertEqual(self.run_cmd("update"), 0)
        # stale: edit a section body length
        p = self.repo / "a.ko.md"
        p.write_text(p.read_text(encoding="utf-8") + "\n추가 줄\n",
                     encoding="utf-8")
        self.assertEqual(self.run_cmd("check"), 1)
        self.assertEqual(self.run_cmd("update"), 0)
        # ko/en sync break
        en = self.repo / "a.md"
        en.write_text(en.read_text(encoding="utf-8").replace("[111aaa]", "[222bbb]"),
                      encoding="utf-8")
        self.assertEqual(self.run_cmd("check"), 1)
        en.write_text(en.read_text(encoding="utf-8").replace("[222bbb]", "[111aaa]"),
                      encoding="utf-8")
        # user document hash
        u = self.repo / "u.ko.md"
        u.write_text(u.read_text(encoding="utf-8") + "\n## 절 [333ccc]\n",
                     encoding="utf-8")
        self.assertEqual(self.run_cmd("check"), 1)
        # duplicate in another document
        write(self.repo / "b.ko.md", AGENT + "## 다른 절 [a1b2c3]\n\n본문\n")
        self.assertEqual(self.run_cmd("update"), 1)

    def test_assign(self):
        f = self.repo / "c.ko.md"
        write(f, AGENT + "## 제목 하나\n\n```\n## 코드 안 제목\n```\n\n## 제목 둘 [444ddd]\n")
        self.assertEqual(self.run_cmd("assign", str(f)), 0)
        text = f.read_text(encoding="utf-8")
        self.assertRegex(text, r"## 제목 하나 \[[0-9a-f]{6}\]")
        self.assertIn("## 코드 안 제목\n", text)
        self.assertIn("[444ddd]", text)


if __name__ == "__main__":
    unittest.main()
