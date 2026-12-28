# Google Trends, YouTube search: is a topic searched more in one country than another? (share of that country's searches)
import json,os,sys,time,urllib.parse,urllib.request,http.cookiejar
cj=http.cookiejar.CookieJar(); op=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj)); op.addheaders=[('User-Agent','Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/131 Safari/537.36')]
def get(u,skip):
    if not len(cj):
        try: op.open('https://trends.google.com/?geo=US',timeout=20).read()
        except Exception as e: print('home',e)
    for k in range(3):
        try: return json.loads(op.open(u,timeout=25).read().decode()[skip:])
        except Exception as e: print('retry',e); time.sleep(20*(k+1))
def averages(word,geo):
    """Average share of searches in each country, 0 to 100, compared with each other."""
    req={"comparisonItem":[{"keyword":word,"geo":g,"time":"today 12-m"} for g in geo],"category":0,"property":"youtube"}
    r=get('https://trends.google.com/trends/api/explore?'+urllib.parse.urlencode(dict(hl='en-US',tz='-330',req=json.dumps(req))),4)
    x=[y for y in r['widgets'] if y['id']=='TIMESERIES'] if r else []
    d=get('https://trends.google.com/trends/api/widgetdata/multiline?'+urllib.parse.urlencode(dict(hl='en-US',tz='-330',req=json.dumps(x[0]['request']),token=x[0]['token'])),5) if x else None
    time.sleep(4); return d and d['default'].get('averages') or None
if __name__=='__main__':
    GEO=os.environ.get('GEO','US,CA,IN').split(',')
    for w in sys.argv[1:]: print('TREND',w,'/'.join(GEO),averages(w,GEO))
