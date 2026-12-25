import unittest
import io
import json
from tools.nhtsa_recalls import fetch
from tools.validate import validate

class Tests(unittest.TestCase):
    def test_metadata(self):
        n,s,approved=validate()
        self.assertEqual(n,12)
        self.assertGreaterEqual(s,10)
        self.assertEqual(len(approved),12)
    def test_recall_lookup_mock(self):
        sample={"results":[{"NHTSACampaignNumber":"TEST000000","Component":"TEST","ReportReceivedDate":"01/01/2000","Summary":"Synthetic fixture; must not be copied"}]}
        def fake(req,timeout):
            self.assertIn("model=X5",req.full_url)
            self.assertIn("modelYear=2022",req.full_url)
            self.assertEqual(timeout,25)
            return io.BytesIO(json.dumps(sample).encode())
        result=fetch("BMW","X5",2022,opener=fake)
        self.assertEqual(result["campaigns"][0]["NHTSACampaignNumber"],"TEST000000")
        self.assertNotIn("Summary",result["campaigns"][0])
    def test_bad_year(self):
        with self.assertRaises(ValueError):
            fetch("BMW","X5",0)
if __name__ == "__main__":
    unittest.main()
