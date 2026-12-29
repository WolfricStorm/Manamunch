"""Offline regression for release automation; no network or credentials."""
import importlib.util
import os, tempfile, shutil, unittest, zipfile
from pathlib import Path
from unittest.mock import patch
spec=importlib.util.spec_from_file_location('publish', Path(__file__).with_name('publish-stores.py'))
p=importlib.util.module_from_spec(spec); spec.loader.exec_module(p)
class Publishing(unittest.TestCase):
    def test_versions(self):
        for v in ['v0.9.93','v0.9.92','v0.9.93.0','v0.9.93;whoami','0.9.94']:
            with self.assertRaises(RuntimeError): p.validate_tag(v,True)
        self.assertEqual(p.validate_tag('v0.9.94',True),'0.9.94')
    def test_zip_path(self):
        with tempfile.TemporaryDirectory() as root:
            path=Path(root)/'bad.zip'
            with zipfile.ZipFile(path,'w') as z: z.writestr('../bad','bad')
            with self.assertRaises(RuntimeError): p.zip_contents(path)
    def test_duplicate_zip(self):
        with tempfile.TemporaryDirectory() as root:
            path=Path(root)/'bad.zip'
            with zipfile.ZipFile(path,'w') as z: z.writestr('folder/../bad','bad')
            with self.assertRaises(RuntimeError): p.zip_contents(path)
    def test_chrome_published(self):
        with patch.dict(os.environ, {"CHROME_CLIENT_ID":"fake","CHROME_CLIENT_SECRET":"fake","CHROME_REFRESH_TOKEN":"fake","CHROME_PUBLISHER_ID":"fake"}):
            responses=[(200,{"access_token":"fake"}),(200,{"itemId":p.CHROME_ID,"publishedItemRevisionStatus":{"state":"PUBLISHED","distributionChannels":[{"crxVersion":"0.9.94"}]}})]
            with patch.object(p,'request',side_effect=responses) as req:
                p.chrome(Path('.'),'0.9.94')
                self.assertEqual(req.call_count,2)
    def test_chrome_in_review(self):
        with patch.dict(os.environ, {"CHROME_CLIENT_ID":"fake","CHROME_CLIENT_SECRET":"fake","CHROME_REFRESH_TOKEN":"fake","CHROME_PUBLISHER_ID":"fake"}):
            responses=[(200,{"access_token":"fake"}),(200,{"itemId":p.CHROME_ID,"submittedItemRevisionStatus":{"state":"PENDING_REVIEW","distributionChannels":[{"crxVersion":"0.9.94"}]}})]
            with patch.object(p,'request',side_effect=responses) as req:
                with self.assertRaises(RuntimeError): p.chrome(Path('.'),'0.9.95')
                self.assertEqual(req.call_count,2)
    def test_chrome_upload_then_publish(self):
        with tempfile.TemporaryDirectory() as root, patch.dict(os.environ, {"CHROME_CLIENT_ID":"fake","CHROME_CLIENT_SECRET":"fake","CHROME_REFRESH_TOKEN":"fake","CHROME_PUBLISHER_ID":"fake"}):
            directory=Path(root)
            p.packages(directory,'0.9.94')[0].write_bytes(b'zip')
            responses=[(200,{"access_token":"fake"}),(200,{"itemId":p.CHROME_ID}),(200,{"uploadState":"IN_PROGRESS"}),(200,{"lastAsyncUploadState":"SUCCEEDED"}),(200,{})]
            with patch.object(p,'request',side_effect=responses) as req, patch.object(p.time,'sleep'):
                p.chrome(directory,'0.9.94')
                self.assertTrue(req.call_args.args[0].endswith(':publish'))
    def test_firefox_requires_source(self):
        with tempfile.TemporaryDirectory() as root, patch.object(p,'amo') as amo:
            with self.assertRaises(RuntimeError): p.firefox(Path(root),'0.9.94')
            amo.assert_not_called()
    def test_firefox_source_sent_with_version(self):
        with tempfile.TemporaryDirectory() as root:
            directory=Path(root)
            source=directory/'ManaMunch-reviewer-source-v0.9.94.zip'
            source.write_bytes(b'private')
            responses=[(404,{}),(200,{"uuid":"a1b2"}),(200,{"processed":True,"valid":True,"version":"0.9.94"}),(201,{"version":"0.9.94"}),(200,{})]
            with patch.object(p,'amo',side_effect=responses) as amo:
                p.firefox(directory,'0.9.94')
                self.assertEqual(amo.call_args_list[3].args[3],{'source':source})
    def test_firefox_bad_validation(self):
        with tempfile.TemporaryDirectory() as root:
            directory=Path(root)
            (directory/'ManaMunch-reviewer-source-v0.9.94.zip').write_bytes(b'private')
            with patch.object(p,'amo',side_effect=[(404,{}),(200,{"uuid":"a1b2"}),(200,{"processed":True,"valid":False,"version":"0.9.94"})]) as amo:
                with self.assertRaises(RuntimeError): p.firefox(directory,'0.9.94')
                self.assertEqual(amo.call_count,3)
if __name__=='__main__': unittest.main()
