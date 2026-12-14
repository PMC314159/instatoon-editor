import urllib.request, json, pathlib, concurrent.futures
ROOT = pathlib.Path(__file__).parent / 'fonts'
ROOT.mkdir(exist_ok=True)
families = ['Inter Tight','Montserrat','DM Sans','Bebas Neue','Playfair Display','Cormorant Garamond','DM Serif Display','Noto Sans KR','Noto Serif KR','Gowun Batang','Nanum Myeongjo','Black Han Sans','Jua','Do Hyeon','Gaegu','Gamja Flower','Gowun Dodum','Poor Story','Cute Font','Sunflower']
def get(url):
    return urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'InstatoonEditor'}),timeout=90).read()
def fetch(family):
    slug=family.lower().replace(' ','')
    files=json.loads(get('https://api.github.com/repos/google/fonts/contents/ofl/'+slug))
    fonts=[f for f in files if f['name'].endswith('.ttf') and 'Italic' not in f['name']]
    preferred=next((f for f in fonts if 'Regular' in f['name']),fonts[0])
    for f in [preferred]+[f for f in files if f['name']=='OFL.txt']:
        (ROOT/(slug+('.ttf' if f['name'].endswith('.ttf') else '-OFL.txt'))).write_bytes(get(f['download_url']))
    return family
if __name__=='__main__':
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        for result in pool.map(fetch,families): print(result,flush=True)
    (ROOT/'pretendard.woff2').write_bytes(get('https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/packages/pretendard/dist/web/variable/woff2/PretendardVariable.woff2'))
    (ROOT/'pretendard-LICENSE.txt').write_bytes(get('https://raw.githubusercontent.com/orioncactus/pretendard/main/LICENSE'))
    (ROOT/'aileron.woff2').write_bytes(get('https://cdn.jsdelivr.net/npm/@fontsource/aileron/files/aileron-latin-400-normal.woff2'))
    (ROOT/'aileron-LICENSE.txt').write_bytes(get('https://cdn.jsdelivr.net/npm/@fontsource/aileron/LICENSE'))
