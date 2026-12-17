import sys
import json
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "brandkit-community/scripts"))
from validate_delivery import validate

class DeliveryTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        categories = ("strategy","logo","palette","typography","guide","provenance")
        self.data = dict(approval="approved", visual_review="approved", status="complete",
            deliverables={k:[k+".txt"] for k in categories},
            fonts=[dict(family="Synthetic",source="fixture",redistributable=True,files=["font.ttf"],license_file="license.txt")],
            contrast=[dict(foreground="#000000",background="#FFFFFF")])
        for name in [k+".txt" for k in categories]+["font.ttf","license.txt"]:
            (self.root/name).write_text("synthetic structural fixture")
    def run_check(self):
        (self.root/"manifest.json").write_text(json.dumps(self.data))
        return validate(self.root)
    def test_complete(self):
        self.assertEqual(self.run_check(), [])
    def test_missing_font(self):
        (self.root/"font.ttf").unlink()
        self.assertTrue(self.run_check())
    def test_missing_approval(self):
        self.data["approval"]="pending"
        self.assertTrue(self.run_check())
    def test_contrast(self):
        self.data["contrast"][0]["foreground"]="#EEEEEE"
        self.assertTrue(self.run_check())
    def test_path_escape(self):
        self.data["deliverables"]["logo"]=["../outside.svg"]
        self.assertTrue(self.run_check())
    def test_empty_category(self):
        self.data["deliverables"]["guide"]=[]
        self.assertTrue(self.run_check())
