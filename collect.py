"""Public RSS collector; no AI-generated facts or invented summaries."""
import json,datetime,email.utils,urllib.request,urllib.parse,xml.etree.ElementTree as ET,re,html,pathlib
ROOT=pathlib.Path(__file__).parent; NOW=datetime.datetime.now(datetime.timezone.utc); cutoff=NOW-datetime.timedelta(days=30)
COMPANIES=['Google','OpenAI','Anthropic','Meta','SpaceX','X (Twitter)','TikTok','LINEヤフー','Amazon Ads','Prime Video','ABEMA','TVer','U-NEXT']
GENERAL=set(COMPANIES[:7]); AD_TERMS=re.compile(r'広告|advertis|ad tech|marketing|campaign|sponsor|収益化|マネタイズ|promot',re.I)
# Google News RSS is a discovery source; original links and source names are retained.
def feed(company):
 q=company+' (新機能 OR 発表 OR launch OR update)' if company in GENERAL else company+' (広告 OR advertising OR ads)'
 return 'https://news.google.com/rss/search?'+urllib.parse.urlencode({'q':q,'hl':'ja','gl':'JP','ceid':'JP:ja'})
def text(el,name):
 n=el.find(name);return ''.join(n.itertext()).strip() if n is not None else ''
def collect():
 items={}
 for company in COMPANIES:
  try:
   req=urllib.request.Request(feed(company),headers={'User-Agent':'Mozilla/5.0 LAUNCH-WATCH/1.0'})
   with urllib.request.urlopen(req,timeout=18) as res: xml=res.read()
   root=ET.fromstring(xml)
   for entry in root.findall('.//item'):
    title=html.unescape(text(entry,'title')); url=text(entry,'link'); pub=text(entry,'pubDate')
    try: date=email.utils.parsedate_to_datetime(pub).astimezone(datetime.timezone.utc)
    except Exception:continue
    if date<cutoff or date>NOW+datetime.timedelta(days=1) or not url:continue
    if company not in GENERAL and not AD_TERMS.search(title):continue
    source=text(entry,'source') or 'Google News RSS'
    # RSS snippets are not treated as confirmed article content.
    item={'title':title,'url':url,'date':date.date().isoformat(),'company':company,'source':source,'kind':'secondary','summary':'記事の見出しを収録しています。詳細は原文をご確認ください。'}
    items[url]=item
  except Exception as e:print(company,repr(e))
 result=sorted(items.values(),key=lambda x:x['date'],reverse=True)
 target=ROOT/'data/news.json';target.parent.mkdir(exist_ok=True)
 # Preserve existing results on temporary total network failure.
 if result:target.write_text(json.dumps({'updated_at':NOW.isoformat(),'articles':result},ensure_ascii=False,indent=2),encoding='utf-8')
 print('collected',len(result))
if __name__=='__main__':collect()
