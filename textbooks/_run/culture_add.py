import sys,re,json,glob; sys.path.insert(0,'.'); sys.path.insert(0,'_run')
from fp import *
import pinyin_gen as pg
lex={}
for o in sorted(glob.glob('content_b*.json')):
    try: lex.update(pg.build_lexicon(json.load(open(o))))
    except Exception: pass
P={'，':',','。':'.','？':'?','！':'!','：':':','；':';','、':',','“':'"','”':'"'}
def py(zh):
    s=pg.pinyin(zh,lex)
    for k,v in P.items(): s=s.replace(k,v)
    s=re.sub(r'\s+([,.?!:;"])',r'\1',s)
    return re.sub(r'(^|[.?!]\s+)([a-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ])',lambda m:m.group(1)+m.group(2).upper(),s).strip()
R='ladder v1 J6: culture block names an explicit comparison with the learner\'s own context'
ADD={
(1,3):('在澳大利亚，办喜事常常用白色；在中国，办喜事用红色，不用白色。','In Australia a wedding is often white; in China a celebration is red, and white is avoided.'),
(1,4):('在英文里，人们说用“脑”想；在中文里，人们说“心里想”。','In English people say they think with the head; in Chinese they say 心里想, thinking in the heart.'),
(2,2):('在中国，上课回答问题，学生常常站起来；在澳大利亚的学校，学生常常坐着回答。','In China a student often stands to answer in class; in Australian schools students usually answer sitting down.'),
(2,8):('在英文里，一个词 friend 就可以说很多朋友；在中文里，同学、同事、发小、老朋友，说的是不同的朋友。','In English one word, friend, covers many people; Chinese has separate words — 同学, 同事, 发小, 老朋友 — for different kinds of friend.'),
(3,8):('在澳大利亚，春节在夏天，很多城市也有舞狮和年货市场；住得远、回不了家的人，就用手机跟家人一起过年。','In Australia Spring Festival falls in summer, and many cities have lion dances and festival markets; people who live far away and cannot get home celebrate with family over the phone.'),
}
for (b,u),(zh,en) in ADD.items():
    c=block(b,u,'culture')
    setval(b,u,'culture',['body_zh'],c['body_zh']+zh,R)
    setval(b,u,'culture',['body_en'],c['body_en']+' '+en,R)
    if 'body_pinyin' in c: setval(b,u,'culture',['body_pinyin'],c['body_pinyin']+' '+py(zh),R)
save()
