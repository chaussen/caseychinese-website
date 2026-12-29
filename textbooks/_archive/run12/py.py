import json
p='/home/user/caseychinese-website/textbooks/content_b2.json'; t=open(p).read(); D=json.loads(t)
P={(1,12):'Dì-11 tí lǐ, nǎinai wèn le liǎng gè wèntí. Xiànzài nǐ lái huídá nǎinai, yě shuō yi shuō nǐ de zuótiān hé jīntiān. Tóngxué zuò nǎinai, tīng wán yǐhòu, shuō yí jiàn tīng dào de shì. Ránhòu huàn yi huàn.',
(4,6):'Tīng lǎoshī dú yí gè liúyán, xiě xiàlai: shéi? Diànhuà duōshao? Xīngqī jǐ? Jǐ diǎn? Zuò shénme?',
(4,14):'Sān gè rén yì zǔ. Dì-yī gè rén xiǎoshēng shuō yì zhǒng zìjǐ xǐhuan de huódòng, xué le jǐ cì cái xuéhuì. Dì-èr gè rén gàosu dì-sān gè rén, dì-sān gè rén zài shuō huílai. Shuōduì le méiyǒu? Huàn yí gè rén xiān shuō, zài lái yí cì.',
(4,18):'Xiě yi xiě nǐ xià gè xīngqī zuò shénme, měi tiān xiě yí jù, xiě shàng “shàngwǔ” “xiàwǔ” huòzhě jǐ diǎn. Yǒu liǎng tiān yào xiě “méi shì”.',
(6,4):'Tīng lǎoshī dú sān gè mài dōngxi de rén zài shìchǎng shàng jiàomài, xiě xiàlai: mài shénme? Duōshao qián? Xiān dú yi dú: xīguā, jīn (yì jīn shì bàn gōngjīn).',
(8,16):'Sān gè rén yǎn yi yǎn. Xiǎohóng dǎ diànhuà qǐng Leo qù kàn lánqiú sài, yào shuō nǎ yì tiān, jǐ diǎn. Leo de gēge jiē diànhuà. Gēge xuǎn yì zhāng kǎ, kànzhe kǎ huídá. Rúguǒ Leo bù néng lái jiē diànhuà, gēge jiù gàosu tā Xiǎohóng shuō le shénme, Leo zài gěi Xiǎohóng huíhuà. Zài huàn rén yǎn, xuǎn lìng yì zhāng kǎ.',
(8,17):'Wèn tóngxué, tián yì zhāng kǎ. Tóngxué huídá wán le, kěyǐ wèn nǐ: “Nǐ ne?” Nǐ yě shuō yi shuō. Nǐ zài duō wèn tā yí gè wèntí: “Zhēn de ma? Wèishénme? Shénme shíhou?” Bǎ nǐ duō wèn de wèntí xiě zài kǎ shàng.'}
for (u,n),v in P.items():
    it=next(i for x in D['bands'][0]['units'][u-1]['blocks'] if x['type']=='exercises' for i in x['items'] if i['n']==n); assert 'prompt_pinyin' in it; it['prompt_pinyin']=v
l=t.split('\n')[1]; open(p,'w').write(json.dumps(D,ensure_ascii=False,indent=len(l)-len(l.lstrip()))+('\n' if t.endswith('\n') else ''))
