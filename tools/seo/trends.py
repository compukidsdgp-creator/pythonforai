# Google Trends, YouTube search: is a topic searched more in one country than another? (share of that country's searches)
import json,os,sys,time,urllib.parse,urllib.request,http.cookiejar
cj=http.cookiejar.CookieJar(); op=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj)); op.addheaders=[('User-Agent','Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/131 Safari/537.36')]
try: op.open('https://trends.google.com/?geo=US',timeout=20).read()
except Exception as e: print('home',e)
def get(u,skip):
    for k in range(3):
        try: return json.loads(op.open(u,timeout=25).read().decode()[skip:])
        except Exception as e: print('retry',e); time.sleep(20*(k+1))
GEO=os.environ.get('GEO','US,CA,IN').split(',')
for w in sys.argv[1:]:
    req={"comparisonItem":[{"keyword":w,"geo":g,"time":"today 12-m"} for g in GEO],"category":0,"property":"youtube"}
    r=get('https://trends.google.com/trends/api/explore?'+urllib.parse.urlencode(dict(hl='en-US',tz='-330',req=json.dumps(req))),4)
    if not r: print('TREND',w,'none'); continue
    x=[y for y in r['widgets'] if y['id']=='TIMESERIES'][0]
    d=get('https://trends.google.com/trends/api/widgetdata/multiline?'+urllib.parse.urlencode(dict(hl='en-US',tz='-330',req=json.dumps(x['request']),token=x['token'])),5)
    print('TREND',w,'/'.join(GEO),d and d['default'].get('averages')); time.sleep(4)
