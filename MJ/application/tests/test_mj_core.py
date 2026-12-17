import tempfile, unittest
from pathlib import Path
from mj_core import MJRegistry

class MJRegistryTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.mj=MJRegistry(Path(self.tmp.name)/"test.sqlite3")
        self.source=self.mj.add_source("Example University Repository","repository","https://repository.example.edu")
        self.resource=self.mj.add_resource("A scholarly study","article",source_id=self.source["id"],doi="10.0000/example")
    def tearDown(self): self.tmp.cleanup()
    def test_register_and_search(self):
        self.assertEqual(len(self.mj.search("scholarly")),1)
    def test_new_sources_start_proposed(self):
        self.assertEqual(self.source["status"], "proposed")

    def test_retrieval_is_denied_even_if_client_claims_authority(self):
        with self.assertRaises(PermissionError):
            self.mj.record_retrieval(self.resource["id"], "official_api", "retrieved")
    def test_unauthorised_retrieval_blocked(self):
        with self.assertRaises(PermissionError):
            self.mj.record_retrieval(self.resource["id"],"unknown","blocked")
    def test_verification_requires_evidence(self):
        with self.assertRaises(ValueError): self.mj.verify(self.resource["id"],"V1","")
        self.assertEqual(self.mj.verify(self.resource["id"],"V1","Publisher metadata checked")["verification_level"],"V1")
    def test_audit_trail(self):
        self.assertGreaterEqual(len(self.mj.audit_log(self.resource["id"])),1)

if __name__=="__main__": unittest.main()
