import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from catalog import OWNER, START, END, discover, render, update


def project(name, **kw):
    return dict(name=name,owner={"login":OWNER},private=False)|kw


def release(name, tag="v1", assets=(), **kw):
    return dict(tag_name=tag, published_at="2026-12-30T00:00:00Z", draft=False,
        prerelease=False, assets=[dict(name=a,state='uploaded',download_count=7,
        browser_download_url=f"https://github.com/{OWNER}/{name}/releases/download/{tag}/{a}") for a in assets])|kw


class CatalogTests(unittest.TestCase):
    def test_discovery(self):
        data=[project("SRM-Example"),project("SRM-Secret",private=True),project("Other"),
              project("SRM-Foreign",owner={"login":"other"}),project("SRM-Old",archived=True)]
        result=render(discover(lambda url:data if url.startswith("/users") else [release("SRM-Example",draft=True)]))
        self.assertIn("No public release",result)
        self.assertIn("Archived",result)
        for word in ("Secret","Foreign","Other","Download SPK"):
            self.assertNotIn(word,result)

    def test_published(self):
        name="SRM-Demo"
        def show(assets):
            return render({name:(project(name,description="<script>@me [click](x)"),[release(name,assets=assets,prerelease=True)])})
        out=show(["one.spk","SHA256SUMS.txt"])
        for word in ("7 SPK downloads","Checksums","Download SPK","Community preview"):
            self.assertIn(word,out)
        for word in ("<script>","@me","[click]"):
            self.assertNotIn(word,out)
        self.assertIn("Choose an SPK",show(["a.spk","b.spk"]))
        self.assertIn("No SPK",show(["a.zip"]))

    def test_safety(self):
        with self.assertRaises(RuntimeError): discover(lambda path:[])
        with TemporaryDirectory() as tmp:
            p=Path(tmp)/"README.md"
            p.write_text("test")
            with self.assertRaises(ValueError):update(p,"broken")
            p.write_text("before"+START+END+"after")
            update(p,"test")
            data=p.read_bytes()
            update(p,"test")
            self.assertEqual(p.read_bytes(),data)
            self.assertTrue(p.read_text().endswith("after"))

    def test_latest_public(self):
        n = "SRM-New"
        releases = [release(n,"v3",draft=True), release(n,"v2",assets=["fresh.spk"]),
                    release(n,"v1",published_at="2025-01-01T00:00:00Z")]
        out = render(discover(lambda url:[project(n)] if url.startswith("/users") else releases))
        self.assertIn("fresh.spk",out)
        self.assertNotIn("v3",out)
        self.assertNotIn("v1",out)

    def test_pages(self):
        import io, json
        from unittest.mock import patch
        import catalog
        responses=[io.BytesIO(json.dumps(list(range(100))).encode()),io.BytesIO(b'[100]')]
        with patch.dict("os.environ",GH_TOKEN="fixture"), patch("catalog.urlopen",side_effect=responses) as fetch:
            self.assertEqual(list(catalog.pages("/example")),list(range(101)))
            self.assertTrue(fetch.call_args.args[0].full_url.endswith("&page=2"))
