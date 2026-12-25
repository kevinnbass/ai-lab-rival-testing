"""Leads for METHOD.md 2.9: in each saved filing, the passages where another lab of the 33 stands near a word of competition or ranking, and coded names ("Company A is ..."). Prints the closest passages per pair; a person reads them.
python3 -I scripts/rival_scan.py [FILER ...]"""
import re, sys
from pathlib import Path
H = Path(__file__).resolve().parents[1] / 'helpers'
FILES = {
    'Anthropic': ['n9/pages/anth_424b4.txt'], 'SpaceX': ['n9/pages/424b4.txt', 'n8/pages/spacex_424b4.txt', 'n8/pages/spacex_10q.txt'], 'Google': ['n8/pages/alphabet_10k.txt', 'n8/pages/alphabet_10q.txt'], 'Meta': ['n8/pages/meta_10k.txt', 'n8/pages/meta_10q.txt'],
    'Microsoft': ['n8/pages/microsoft_10k.txt', 'n8/pages/microsoft_10q.txt'], 'Amazon': ['n8/pages/amazon_10k.txt', 'n8/pages/amazon_10q.txt'], 'Nvidia': ['n8/pages/nvidia_10k.txt', 'n8/pages/nvidia_10q.txt'], 'Apple': ['n8/pages/apple_10k.txt'], 'IBM': ['n8/pages/ibm_10k.txt', 'n8/pages/ibm_x100.txt'],
    'MiniMax': ['k3/pages/mmpros.txt', 'n9/pages/minimax-ar2025.txt'], 'Z.ai': ['k3/pages/zppros.txt', 'n9/pages/zai-ar2025.txt'], 'Alibaba': ['n9/pages/baba-20f2026.txt', 'n9/pages/baba-ar2026.txt'], 'Baidu': ['n9/pages/baidu-20f2025.txt'],
    'Tencent': ['n9/pages/tencent-ar2025.txt'], 'Xiaomi': ['n9/pages/xiaomi-ar2025.txt'], 'Meituan': ['n9/pages/meituan-ar2025.txt', 'n11/pages/meituan-om202611.txt'], 'JD.com': ['n9/pages/jd-20f2025.txt'], 'Huawei': ['n9/pages/huawei-ar2025.txt'],
    'China Telecom': ['n9/pages/ct-ar2025.txt'], 'China Mobile': ['n9/pages/cm-ar2025.txt'], 'SenseTime': ['n14/pages/pros.flat.txt', 'n14/pages/ar25.flat.txt', 'n14/pages/ir26.flat.txt'], 'iFlytek': ['n15/pages/pros_feb.txt', 'n15/pages/ar25.txt']}
N = {'OpenAI': r'OpenAI|ChatGPT', 'Anthropic': r'Anthropic|\bClaude\b', 'Google': r'Google|Alphabet|Gemini|谷歌', 'SpaceX': r'SpaceX|\bxAI\b|\bGrok\b|X Corp|Twitter', 'Meta': r'\bMeta\b(?! description)|Facebook|\bLlama\b', 'Microsoft': r'Microsoft|Copilot|微软', 'Amazon': r'Amazon|\bAWS\b|亚马逊',
     'Nvidia': r'NVIDIA|Nvidia|英伟达', 'Mistral': r'Mistral', 'Cohere': r'Cohere\b', 'Thinking Machines': r'Thinking Machines', 'Reflection': r'Reflection AI', 'Subquadratic': r'Subquadratic|SubQ', 'Apple': r'\bApple\b|苹果', 'IBM': r'\bIBM\b|International Business Machines',
     'DeepSeek': r'DeepSeek|深度求索', 'Moonshot': r'Moonshot|Kimi|月之暗面', 'Alibaba': r'Alibaba|Qwen|阿里|通义|千问', 'MiniMax': r'MiniMax|稀宇', 'Z.ai': r'Zhipu|Z\.ai|智谱|\bGLM\b', 'StepFun': r'StepFun|阶跃', 'Tencent': r'Tencent|Hunyuan|腾讯|混元', 'ByteDance': r'ByteDance|Doubao|Douyin|字节|豆包',
     'Xiaomi': r'Xiaomi|小米', 'Baidu': r'Baidu|ERNIE|百度|文心', 'Huawei': r'Huawei|华为', 'Ant Group': r'Ant Group|蚂蚁', 'Meituan': r'Meituan|美团', 'JD.com': r'JD\.com|京东', 'China Telecom': r'China Telecom|中国电信', 'China Mobile': r'China Mobile|中国移动', 'SenseTime': r'SenseTime|商汤', 'iFlytek': r'iFLYTEK|iFlytek|科大讯飞'}
W = re.compile(r'compet|rival|\brank|market share|竞争|排名|市场份额|市占', re.I)
want = sys.argv[1:] or list(FILES)
for f in want:
    for rel in FILES[f]:
        p = H / rel
        if not p.is_file():
            print(f'== {f}: NO FILE {rel}')
            continue
        t = re.sub(r'\s+', ' ', p.read_text(errors='ignore'))
        K = [m.start() for m in W.finditer(t)]
        print(f'== {f}: {rel} {len(t)} characters, {len(K)} competition words')
        import bisect
        for b, rx in N.items():
            if b == f:
                continue
            hit = []
            for m in re.finditer(rx, t):
                i = bisect.bisect(K, m.start())
                d = min([abs(K[j] - m.start()) for j in (i - 1, i) if 0 <= j < len(K)] or [9999])
                if d < 260:
                    hit.append((d, m.start()))
            if hit:
                hit.sort()
                d, s = hit[0]
                print(f'  {b} ({len(hit)}x): …{t[max(0, s - 170):s + 130]}…')
        for m in list(re.finditer(r'Company [A-Z](?:,| is) (?:a|an|founded)\b.{0,150}', t))[:16]:
            print('  CODED', m.group(0)[:170])
