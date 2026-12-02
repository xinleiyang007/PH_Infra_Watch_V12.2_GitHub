import unittest
from datetime import datetime,timezone
from email.utils import format_datetime
from scripts.collect import classify,parse,clean
class Tests(unittest.TestCase):
 def test_solar(self):self.assertIn('solar',classify('solar farm tender')[0])
 def test_role(self):self.assertIn('epc',classify('solar tender')[2])
 def test_conflict(self):self.assertEqual(classify('solar contract awarded and commercial operation')[1],'unknown')
 def test_no_sector(self):self.assertEqual(classify('sports news')[0],[])
 def test_clean(self):self.assertEqual(clean('<p>hello &amp; world</p>'),'hello & world')
 def test_feed(self):
  b=f'<rss><channel><item><title>Philippines solar farm tender</title><link>https://example.com/a</link><pubDate>{format_datetime(datetime.now(timezone.utc))}</pubDate></item></channel></rss>'.encode();r=parse(b,{'name':'test'});self.assertEqual(len(r),1);self.assertFalse(r[0]['verified']);self.assertEqual(r[0]['body_status'],'not_fetched');self.assertEqual(r[0]['id'],parse(b,{'name':'test'})[0]['id'])
 def test_invalid_date(self):self.assertEqual(parse(b'<rss><channel><item><title>solar</title></item></channel></rss>',{'name':'test'}),[])
