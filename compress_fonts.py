from pathlib import Path
from fontTools.ttLib import TTFont
import concurrent.futures
import brotli

# Font glyph data is unchanged; moderate Brotli quality keeps packaging fast.
_compress=brotli.compress
def fast_compress(data, **kwargs):
    kwargs['quality']=5
    return _compress(data, **kwargs)
brotli.compress=fast_compress

root=Path(__file__).parent/'fonts'
def compress(path):
    font=TTFont(path)
    font.flavor='woff2'
    target=path.with_suffix('.woff2')
    font.save(target)
    font.close()
    # Remove only the corresponding original after a successful conversion.
    if target.stat().st_size>0:
        path.unlink()
    return target.name

if __name__=='__main__':
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        for name in pool.map(compress,root.glob('*.ttf')):
            print(name,flush=True)
